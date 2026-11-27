"""Layer unpacking with OCI whiteout semantics.

An image layer is a tar archive whose deletions are encoded as files named
``.wh.<name>`` (delete one entry) or ``.wh..wh..opq`` (clear the directory).
Applying layers in manifest order reproduces the image's root filesystem.
"""

import os
import posixpath
import shutil
import tarfile
from pathlib import Path, PurePosixPath
from typing import Iterable

WHITEOUT_PREFIX = ".wh."
OPAQUE_WHITEOUT = ".wh..wh..opq"


def _safe_member_path(root: Path, name: str) -> Path:
    pure = PurePosixPath(name)
    if pure.is_absolute() or ".." in pure.parts:
        raise ValueError(f"unsafe path in layer: {name!r}")
    return root.joinpath(*pure.parts)


def _remove(path: Path) -> None:
    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.is_dir():
        shutil.rmtree(path)


def _clear_directory(path: Path) -> None:
    if not path.is_dir():
        return
    for child in path.iterdir():
        _remove(child)


def apply_layer(tar_path: Path, root: Path) -> dict[str, int]:
    """Apply one layer tar onto ``root``; returns counters for logging."""
    stats = {"entries": 0, "whiteouts": 0, "opaque": 0}
    root.mkdir(parents=True, exist_ok=True)

    with tarfile.open(tar_path, "r:*") as archive:
        for member in archive:
            normalized = posixpath.normpath(member.name)
            if normalized in ("", "."):
                continue
            if normalized.startswith("./"):
                normalized = normalized[2:]

            parent, base = posixpath.split(normalized)

            if base == OPAQUE_WHITEOUT:
                _clear_directory(root.joinpath(*PurePosixPath(parent).parts))
                stats["opaque"] += 1
                continue

            if base.startswith(WHITEOUT_PREFIX):
                victim = root.joinpath(*PurePosixPath(parent).parts, base[len(WHITEOUT_PREFIX) :])
                _remove(victim)
                stats["whiteouts"] += 1
                continue

            destination = _safe_member_path(root, normalized)
            destination.parent.mkdir(parents=True, exist_ok=True)

            if member.isdir():
                destination.mkdir(exist_ok=True)
            elif member.issym():
                if destination.exists() or destination.is_symlink():
                    _remove(destination)
                os.symlink(member.linkname, destination)
            elif member.islnk():
                source = _safe_member_path(root, posixpath.normpath(member.linkname))
                if destination.exists():
                    _remove(destination)
                try:
                    os.link(source, destination)
                except OSError:
                    shutil.copy2(source, destination)
            elif member.isfile():
                extracted = archive.extractfile(member)
                if extracted is None:
                    continue
                with extracted, destination.open("wb") as out:
                    shutil.copyfileobj(extracted, out)
                os.chmod(destination, member.mode & 0o777)
            else:
                continue

            stats["entries"] += 1

    return stats


def apply_layers(layers: Iterable[Path], root: Path) -> dict[str, int]:
    total = {"entries": 0, "whiteouts": 0, "opaque": 0}
    for layer in layers:
        stats = apply_layer(layer, root)
        for key, value in stats.items():
            total[key] += value
    return total


def foreign_links(root: Path) -> list[str]:
    """Report absolute or escaping symlinks so callers can audit a rootfs."""
    problems: list[str] = []
    base = root.resolve()
    for directory, dirnames, filenames in os.walk(root, followlinks=False):
        for name in dirnames + filenames:
            path = Path(directory) / name
            if not path.is_symlink():
                continue
            target = os.readlink(path)
            if os.path.isabs(target):
                resolved = (base / target.lstrip("/")).resolve()
            else:
                resolved = (path.parent / target).resolve()
            if base not in resolved.parents and resolved != base:
                problems.append(f"{path.relative_to(root)} -> {target}")
    return problems
