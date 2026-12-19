"""Seed ordinary native caches from pinned, verified release archives."""

import hashlib
import math
import os
import tarfile
import tempfile
import zipfile
from collections.abc import Generator
from contextlib import contextmanager
from contextvars import ContextVar
from importlib.resources import files
from pathlib import Path

import requests
from filelock import FileLock, Timeout
from loguru import logger
from pydantic import ValidationError

from clearml_yolo.adapters.assets.http import download
from clearml_yolo.adapters.assets.hub import ready_bundle_record, restore_bundle_asset
from clearml_yolo.adapters.assets.resolver import asset_destination, release_proxy_url
from clearml_yolo.adapters.assets.storage import promote_asset
from clearml_yolo.adapters.assets.validation import validate_asset
from clearml_yolo.adapters.storage.filesystem import cy_home, file_sha256, write_path
from clearml_yolo.core.assets import AssetSpec, ResolvedAsset
from clearml_yolo.core.weight_bundles import (
    BundleArchive,
    BundleAsset,
    BundleManifest,
    safe_member,
)

type ArchiveStamp = tuple[int, int, int, int]
_verified_archives: ContextVar[dict[Path, ArchiveStamp] | None] = ContextVar("verified_archives", default=None)


def _stamp(path: Path) -> ArchiveStamp:
    stat = path.stat()
    return stat.st_dev, stat.st_ino, stat.st_size, stat.st_ctime_ns


@contextmanager
def archive_verification_session() -> Generator[None, None, None]:
    """Reuse verified archives only within one catalogue preparation attempt."""
    token = _verified_archives.set({})
    try:
        yield
    finally:
        _verified_archives.reset(token)


class BundlePreparationError(ValueError):
    """A project-owned release failure containing only safe diagnostic details."""


def _download_budget() -> float:
    try:
        seconds = float(os.environ.get("CY_WEIGHTS_DOWNLOAD_TIMEOUT", "1800"))
    except ValueError:
        raise BundlePreparationError("CY_WEIGHTS_DOWNLOAD_TIMEOUT must be positive finite seconds") from None
    if seconds <= 0 or not math.isfinite(seconds * 4 + 60):
        raise BundlePreparationError("CY_WEIGHTS_DOWNLOAD_TIMEOUT must be positive finite seconds")
    return seconds


def _attempt_failure(error: Exception) -> str:
    if isinstance(error, requests.HTTPError) and error.response is not None:
        return f"HTTP {error.response.status_code}"
    if isinstance(error, TimeoutError):
        return "download timeout; increase CY_WEIGHTS_DOWNLOAD_TIMEOUT"
    if isinstance(error, BundlePreparationError):
        return str(error)
    if isinstance(error, OSError) and error.errno is not None:
        return f"{type(error).__name__} (errno {error.errno})"
    return type(error).__name__


def load_manifest() -> BundleManifest | None:
    """Read the installed pin only; source checkouts may precede initial packaging."""
    resource = files("clearml_yolo.adapters.assets").joinpath("weights-manifest.json")
    try:
        return BundleManifest.model_validate_json(resource.read_bytes())
    except FileNotFoundError:
        return None


def _verify(path: Path, size: int, digest: str) -> str:
    if path.stat().st_size != size:
        raise BundlePreparationError("archive/member size mismatch")
    actual = file_sha256(path)
    if actual != digest:
        raise BundlePreparationError("archive/member SHA-256 mismatch")
    return actual


def _remember_archive(destination: Path, stamp: ArchiveStamp) -> None:
    if (session := _verified_archives.get()) is not None:
        session[destination] = stamp


def _archive_ready(destination: Path, archive: BundleArchive) -> bool:
    try:
        stamp = _stamp(destination)
        session = _verified_archives.get()
        if session is not None and stamp[2] == archive.size and session.get(destination) == stamp:
            return True
        _verify(destination, archive.size, archive.sha256)
        if _stamp(destination) != stamp:
            raise BundlePreparationError("archive changed during verification")
        _remember_archive(destination, stamp)
    except (OSError, ValueError):
        return False
    return True


def _archive_path(manifest: BundleManifest, archive: BundleArchive) -> Path:
    root = write_path(cy_home() / ".cache" / "clearml-yolo" / "weight-bundles")
    root.mkdir(parents=True, exist_ok=True)
    destination = write_path(root / f"{archive.sha256}.tar")
    seconds = _download_budget()
    with FileLock(str(destination) + ".lock", timeout=seconds * 4 + 60):
        if _archive_ready(destination, archive):
            return destination
        original = f"https://github.com/{manifest.repository}/releases/download/{manifest.release_tag}/{archive.name}"
        try:
            proxy = release_proxy_url(original, os.environ.get("GHR"))
        except ValueError:
            raise BundlePreparationError("Invalid GHR Files remote repository root") from None
        urls = (
            (("GHR Files remote", proxy), ("GitHub release", original))
            if proxy and proxy != original
            else (("GitHub release (GHR not configured)", original),)
        )
        failures: list[str] = []
        with tempfile.NamedTemporaryFile(dir=root, delete=False) as stream:
            staging = Path(stream.name)
        try:
            for route, url in urls:
                for _ in range(2):
                    try:
                        download(url, staging, max_seconds=seconds)
                        _verify(staging, archive.size, archive.sha256)
                        staging.replace(destination)
                        _remember_archive(destination, _stamp(destination))
                    except (OSError, ValueError, requests.RequestException) as error:
                        failures.append(f"{route}: {_attempt_failure(error)}")
                    else:
                        return destination
        finally:
            staging.unlink(missing_ok=True)
    attempts = "; ".join(dict.fromkeys(failures))
    raise BundlePreparationError(
        f"Pinned release {manifest.release_tag} archive {archive.name} unavailable; {attempts}"
    )


def _members(archive: tarfile.TarFile) -> dict[str, tarfile.TarInfo]:
    entries: dict[str, tarfile.TarInfo] = {}
    for entry in archive:
        safe_member(entry.name)
        if not entry.isfile() or entry.name in entries:
            raise ValueError("Unsafe or duplicate bundle member")
        if not entry.name.startswith(("assets/", "LICENSES/")):
            raise ValueError("Unexpected bundle member")
        entries[entry.name] = entry
    return entries


def _copy_member(
    archive: tarfile.TarFile,
    members: dict[str, tarfile.TarInfo],
    member: str,
    target: Path,
    size: int,
    digest: str,
) -> str:
    entry = members.get(member)
    if entry is None or entry.size != size:
        raise ValueError("Missing or invalid bundle member size")
    incoming = archive.extractfile(entry)
    if incoming is None:
        raise ValueError("Missing regular bundle member")
    actual = hashlib.sha256()
    with incoming, target.open("wb") as outgoing:
        while block := incoming.read(1024 * 1024):
            actual.update(block)
            outgoing.write(block)
    computed = actual.hexdigest()
    if computed != digest or target.stat().st_size != size:
        raise BundlePreparationError("archive/member SHA-256 or size mismatch")
    return computed


def _matches(spec: AssetSpec, asset: BundleAsset) -> bool:
    # RF-DETR moved the same checkpoints to a new host. Reconstruct the
    # published identity with the current registry checksum and exact URL path.
    if (
        spec.backend == "rfdetr"
        and spec.revision == "1.13.2"
        and asset.source_revision == "1.11.2"
        and spec.checksum_algorithm == "md5"
        and spec.checksum
        and spec.canonical_url.startswith("https://repo.roboflow.com/rfdetr/")
    ):
        original = spec.canonical_url.replace("https://repo.roboflow.com/", "https://storage.googleapis.com/", 1)
        spec = spec.model_copy(update={"canonical_url": original, "revision": asset.source_revision})
    # Torchvision versions describe the loader, not a revision of the URL checkpoint.
    # Reuse only the same checksum-bearing ResNet request; source/Hub revisions stay exact.
    resnet = (
        spec.backend in {"fasterrcnn", "fcos"}
        and spec.preset in {"resnet50_fpn", "resnet101_fpn"}
        and spec.kind == "weights"
        and spec.hub is None
        and spec.checksum is not None
        and spec.checksum_algorithm == "sha256"
    )
    identity = spec.model_copy(update={"revision": asset.source_revision}).identity if resnet else spec.identity
    return (
        asset.identity == identity
        and asset.backend == spec.backend
        and asset.preset == spec.preset
        and asset.filename == spec.filename
        and asset.source_url == spec.canonical_url
        and (resnet or asset.source_revision == spec.revision)
        and asset.kind == spec.kind
        and (
            (asset.hub is None and spec.hub is None)
            or (
                asset.hub is not None
                and spec.hub is not None
                and asset.hub.repository == spec.hub.repository
                and asset.hub.revision == spec.hub.revision
            )
        )
    )


def _flat_ready(spec: AssetSpec, path: Path) -> ResolvedAsset | None:
    try:
        digest = validate_asset(path, spec)
    except (OSError, ValueError, TypeError, tarfile.TarError, zipfile.BadZipFile):
        return None
    return ResolvedAsset(
        canonical_url=spec.canonical_url,
        path=path.absolute(),
        sha256=digest,
        override=spec.override,
        revision=spec.revision,
    )


def _seed(spec: AssetSpec, manifest: BundleManifest) -> ResolvedAsset:
    asset = next((item for item in manifest.assets if _matches(spec, item)), None)
    if asset is None:
        raise BundlePreparationError(
            f"Pinned release {manifest.release_tag} has no matching asset for "
            f"{spec.backend}/{spec.preset}; install a compatible catalogue and weights pin"
        )
    if spec.hub is not None:
        if (ready := ready_bundle_record(spec)) is not None:
            return ready
    elif (ready := _flat_ready(spec, asset_destination(spec))) is not None:
        return ready
    record = next(item for item in manifest.archives if item.name == asset.archive)
    path = _archive_path(manifest, record)
    scratch = write_path(cy_home() / ".cache" / "clearml-yolo" / "weight-bundles")
    scratch.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="cy-weight-bundle-", dir=scratch) as temporary:
        weight = Path(temporary) / "weight"
        config = Path(temporary) / "config.json"
        with tarfile.open(path, mode="r:") as archive:
            members = _members(archive)
            verified_digest = _copy_member(archive, members, asset.member, weight, asset.size, asset.sha256)
            if asset.hub is not None:
                metadata = asset.hub.config
                _copy_member(archive, members, metadata.member, config, metadata.size, metadata.sha256)
        if spec.hub is not None:
            return restore_bundle_asset(spec, asset, weight, config, verified_digest=verified_digest)
        destination = asset_destination(spec)
        destination.parent.mkdir(parents=True, exist_ok=True)
        with FileLock(str(destination) + ".lock", timeout=1260):
            if (ready := _flat_ready(spec, destination)) is not None:
                return ready

            def validate_staging(item: Path) -> str:
                actual = validate_asset(item, spec)
                if actual != asset.sha256 or item.stat().st_size != asset.size:
                    raise BundlePreparationError("staged weight differs from manifest")
                return actual

            promote_asset(weight, destination, validator=validate_staging)
            return ResolvedAsset(
                canonical_url=spec.canonical_url,
                path=destination.absolute(),
                sha256=asset.sha256,
                override=spec.override,
                revision=spec.revision,
            )


def resolve_bundle_asset(spec: AssetSpec, manifest: BundleManifest | None = None) -> ResolvedAsset:
    """Resolve a pinned asset, retaining its verified publication identity."""
    try:
        selected = manifest if manifest is not None else load_manifest()
        if selected is None:
            raise BundlePreparationError(
                "Packaged weights manifest is missing; reinstall a release with weights-manifest.json"
            )
        return _seed(spec, selected)
    except (
        OSError,
        ValueError,
        TypeError,
        tarfile.TarError,
        Timeout,
        requests.RequestException,
        ValidationError,
        zipfile.BadZipFile,
    ) as error:
        # Never expose raw transport URLs, credentials, or untrusted archive messages.
        reason = _attempt_failure(error)
        logger.warning("Weight release mirror unavailable for {}: {}", spec.identity, reason)
        raise BundlePreparationError(reason) from None


def seed_bundle_asset(spec: AssetSpec, manifest: BundleManifest | None = None) -> str | None:
    """Restore a pinned asset; return a safe reason if release preparation fails."""
    try:
        resolve_bundle_asset(spec, manifest)
    except BundlePreparationError as error:
        return str(error)
    return None
