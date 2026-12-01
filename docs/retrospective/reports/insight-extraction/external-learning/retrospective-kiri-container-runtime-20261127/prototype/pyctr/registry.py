"""Minimal OCI / Docker Registry v2 client.

Only what a runtime needs: resolve a tag to a manifest, pick the manifest
for one platform, and download config + layer blobs with digest checks.
"""

import hashlib
import json
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path

DOCKER_HUB = "registry-1.docker.io"

MANIFEST_ACCEPT = ", ".join(
    [
        "application/vnd.oci.image.index.v1+json",
        "application/vnd.docker.distribution.manifest.list.v2+json",
        "application/vnd.oci.image.manifest.v1+json",
        "application/vnd.docker.distribution.manifest.v2+json",
    ]
)

INDEX_TYPES = {
    "application/vnd.oci.image.index.v1+json",
    "application/vnd.docker.distribution.manifest.list.v2+json",
}


@dataclass(frozen=True)
class Reference:
    registry: str
    repository: str
    tag: str | None = None
    digest: str | None = None

    def __str__(self) -> str:
        if self.digest:
            return f"{self.registry}/{self.repository}@{self.digest}"
        return f"{self.registry}/{self.repository}:{self.tag or 'latest'}"


def parse_reference(text: str) -> Reference:
    """Parse ``alpine``, ``alpine:3.20``, ``ghcr.io/a/b:c`` or ``repo@sha256:...``."""
    text = text.strip()
    if not text:
        raise ValueError("empty image reference")

    digest = None
    if "@" in text:
        text, digest = text.split("@", 1)

    registry = DOCKER_HUB
    rest = text
    first, sep, tail = text.partition("/")
    if sep and ("." in first or ":" in first or first == "localhost"):
        registry, rest = first, tail

    tag = None
    last = rest.rsplit("/", 1)[-1]
    if ":" in last:
        rest, tag = rest.rsplit(":", 1)

    if "/" not in rest and registry == DOCKER_HUB:
        rest = "library/" + rest

    if digest:
        return Reference(registry, rest, None, digest)
    return Reference(registry, rest, tag or "latest", None)


def _parse_challenge(value: str) -> dict[str, str]:
    scheme, _, rest = value.partition(" ")
    out = {"scheme": scheme.lower()}
    for part in rest.split(","):
        key, sep, val = part.strip().partition("=")
        if sep:
            out[key.lower()] = val.strip().strip('"')
    return out


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return "sha256:" + digest.hexdigest()


class RegistryClient:
    def __init__(self, reference: Reference, platform: tuple[str, str] = ("linux", "amd64"), timeout: float = 60.0):
        self.reference = reference
        self.platform = platform
        self.timeout = timeout
        self.scheme = "https"
        self._token: str | None = None

    # -- transport ---------------------------------------------------------
    def _url(self, path: str) -> str:
        return f"{self.scheme}://{self.reference.registry}{path}"

    def _auth_header(self, challenge: str) -> None:
        parsed = _parse_challenge(challenge)
        if parsed.get("scheme") != "bearer" or not parsed.get("realm"):
            raise RuntimeError(f"unsupported auth challenge: {challenge}")

        query = {k: parsed[k] for k in ("service", "scope") if k in parsed}
        url = parsed["realm"]
        if query:
            url += ("&" if "?" in url else "?") + urllib.parse.urlencode(query)

        request = urllib.request.Request(url, headers={"User-Agent": "pyctr/0.1"})
        with urllib.request.urlopen(request, timeout=self.timeout) as response:
            payload = json.load(response)
        self._token = payload.get("token") or payload.get("access_token")
        if not self._token:
            raise RuntimeError("registry token response carried no token")

    def _open(self, path: str, accept: str | None = None) -> urllib.response.addinfourl:
        url = self._url(path)
        headers = {"User-Agent": "pyctr/0.1"}
        if accept:
            headers["Accept"] = accept
        if self._token:
            headers["Authorization"] = f"Bearer {self._token}"

        request = urllib.request.Request(url, headers=headers)
        try:
            return urllib.request.urlopen(request, timeout=self.timeout)
        except urllib.error.HTTPError as exc:
            challenge = exc.headers.get("WWW-Authenticate", "") if exc.headers else ""
            if exc.code == 401 and challenge and not self._token:
                self._auth_header(challenge)
                return self._open(path, accept)
            raise

    def _get_json(self, path: str, accept: str) -> tuple[dict, str, bytes]:
        with self._open(path, accept) as response:
            body = response.read()
            media_type = response.headers.get("Content-Type", "").split(";")[0].strip()
        return json.loads(body), media_type, body

    # -- images ------------------------------------------------------------
    def resolve_manifest(self) -> dict:
        target = self.reference.digest or self.reference.tag or "latest"
        path = f"/v2/{self.reference.repository}/manifests/{target}"
        manifest, media_type, raw = self._get_json(path, MANIFEST_ACCEPT)

        if media_type in INDEX_TYPES or "manifests" in manifest:
            digest = None
            for entry in manifest.get("manifests", []):
                platform = entry.get("platform") or {}
                if platform.get("os") == self.platform[0] and platform.get("architecture") == self.platform[1]:
                    digest = entry.get("digest")
                    break
            if not digest:
                raise RuntimeError(f"no {self.platform[0]}/{self.platform[1]} manifest in index")
            manifest, media_type, raw = self._get_json(
                f"/v2/{self.reference.repository}/manifests/{digest}", MANIFEST_ACCEPT
            )

        expected = "sha256:" + hashlib.sha256(raw).hexdigest()
        if self.reference.digest and expected != self.reference.digest:
            raise RuntimeError(f"manifest digest mismatch: {expected} != {self.reference.digest}")
        return manifest

    def _blob(self, digest: str, blobs_dir: Path) -> Path:
        blobs_dir.mkdir(parents=True, exist_ok=True)
        target = blobs_dir / digest.replace(":", "_")
        if target.exists() and _sha256_file(target) == digest:
            return target

        temporary = target.with_suffix(".part")
        hasher = hashlib.sha256()
        with self._open(f"/v2/{self.reference.repository}/blobs/{digest}") as response, temporary.open("wb") as out:
            for chunk in iter(lambda: response.read(1 << 20), b""):
                hasher.update(chunk)
                out.write(chunk)
        actual = "sha256:" + hasher.hexdigest()
        if actual != digest:
            temporary.unlink(missing_ok=True)
            raise RuntimeError(f"blob digest mismatch: {actual} != {digest}")
        temporary.replace(target)
        return target

    def pull(self, dest: Path) -> dict:
        """Download config + layers into ``dest``; returns config and layer paths."""
        manifest = self.resolve_manifest()
        config_path = self._blob(manifest["config"]["digest"], dest / "blobs")
        layers: list[Path] = []
        for layer in manifest.get("layers", []):
            media_type = layer.get("mediaType", "")
            if "zstd" in media_type:
                raise RuntimeError("zstd layers are not supported by tarfile on this Python")
            layers.append(self._blob(layer["digest"], dest / "blobs"))
        config = json.loads(config_path.read_text(encoding="utf-8"))
        return {"config": config, "layers": layers, "manifest": manifest}


def pull_reference(text: str, dest: Path, platform: tuple[str, str] = ("linux", "amd64")) -> dict:
    client = RegistryClient(parse_reference(text), platform=platform)
    return client.pull(dest)
