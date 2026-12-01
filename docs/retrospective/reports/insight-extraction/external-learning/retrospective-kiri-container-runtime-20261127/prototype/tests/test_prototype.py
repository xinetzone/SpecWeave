"""Unit tests that run on any OS: reference parsing, whiteouts, link audit."""

import io
import os
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pyctr.layers import apply_layer, foreign_links  # noqa: E402
from pyctr.registry import parse_reference  # noqa: E402


def _tar(path: Path, entries: list[tuple[str, bytes | None, str]]) -> Path:
    with tarfile.open(path, "w") as archive:
        for name, payload, kind in entries:
            info = tarfile.TarInfo(name)
            if kind == "file":
                data = payload or b""
                info.size = len(data)
                info.mode = 0o644
                archive.addfile(info, io.BytesIO(data))
            elif kind == "dir":
                info.type = tarfile.DIRTYPE
                info.mode = 0o755
                archive.addfile(info)
            elif kind == "sym":
                info.type = tarfile.SYMTYPE
                info.linkname = (payload or b"").decode()
                archive.addfile(info)
    return path


class ReferenceTests(unittest.TestCase):
    def test_official_image_gets_library_namespace(self):
        self.assertEqual(parse_reference("alpine").repository, "library/alpine")
        self.assertEqual(parse_reference("alpine:3.20").tag, "3.20")

    def test_registry_host_is_split(self):
        ref = parse_reference("ghcr.io/team/app:1.0")
        self.assertEqual(ref.registry, "ghcr.io")
        self.assertEqual(ref.repository, "team/app")
        self.assertEqual(ref.tag, "1.0")

    def test_digest_reference(self):
        digest = "sha256:" + "a" * 64
        ref = parse_reference(f"ghcr.io/team/app@{digest}")
        self.assertIsNone(ref.tag)
        self.assertEqual(ref.digest, digest)

    def test_localhost_with_port(self):
        ref = parse_reference("localhost:5000/app:dev")
        self.assertEqual(ref.registry, "localhost:5000")
        self.assertEqual(ref.repository, "app")


class LayerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "rootfs"
        self.root.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def test_apply_files_and_directories(self):
        layer = _tar(
            Path(self.tmp.name) / "a.tar",
            [("etc", None, "dir"), ("etc/motd", b"hello", "file"), ("bin/sh", b"#!/bin/sh\n", "file")],
        )
        stats = apply_layer(layer, self.root)
        self.assertEqual(stats["entries"], 3)
        self.assertEqual((self.root / "etc/motd").read_bytes(), b"hello")

    def test_whiteout_removes_file(self):
        apply_layer(_tar(Path(self.tmp.name) / "a.tar", [("etc/old", b"1", "file")]), self.root)
        apply_layer(_tar(Path(self.tmp.name) / "b.tar", [("etc/.wh.old", b"", "file")]), self.root)
        self.assertFalse((self.root / "etc/old").exists())

    def test_opaque_whiteout_clears_directory(self):
        apply_layer(
            _tar(Path(self.tmp.name) / "a.tar", [("data", None, "dir"), ("data/a", b"1", "file"), ("data/b", b"2", "file")]),
            self.root,
        )
        apply_layer(_tar(Path(self.tmp.name) / "b.tar", [("data/.wh..wh..opq", b"", "file")]), self.root)
        self.assertEqual(list((self.root / "data").iterdir()), [])

    def test_traversal_is_rejected(self):
        layer = _tar(Path(self.tmp.name) / "evil.tar", [("../escape", b"x", "file")])
        with self.assertRaises(ValueError):
            apply_layer(layer, self.root)

    @unittest.skipIf(os.name == "nt", "creating symlinks needs Developer Mode or admin on Windows")
    def test_escaping_symlink_is_reported(self):
        apply_layer(_tar(Path(self.tmp.name) / "a.tar", [("bin/sh", b"../../etc/passwd", "sym")]), self.root)
        self.assertTrue(foreign_links(self.root))


if __name__ == "__main__":
    unittest.main()
