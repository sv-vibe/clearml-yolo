"""Immutable asset requests and detached execution provenance, without IO."""

import hashlib
import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, field_validator

DEIM_REVISION = "1d2ca42171570c713e78fc6a766ec5104b7f4724"
DFINE_REVISION = "c09540b2475cc6eff45b1e1322bbb28eea19bb26"

SourceKind = Literal["deim-source", "dfine-source"]


class SourceTree(BaseModel):
    """One approved upstream checkout; each tree keeps its own licence and manifest."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    backend: str
    label: str
    directory: str
    repository: str
    revision: str
    manifest: str
    package: str


SOURCE_TREES: dict[SourceKind, SourceTree] = {
    "deim-source": SourceTree(
        backend="deimv2",
        label="DEIMv2",
        directory="DEIMv2",
        repository="https://github.com/Intellindust-AI-Lab/DEIMv2",
        revision=DEIM_REVISION,
        manifest="deim-manifest.json",
        package="engine",
    ),
    # DEIMv2 also ships D-FINE code, but its licence is noncommercial. This is the
    # original Apache-2.0 repository.
    "dfine-source": SourceTree(
        backend="dfine",
        label="D-FINE",
        directory="D-FINE",
        repository="https://github.com/Peterande/D-FINE",
        revision=DFINE_REVISION,
        manifest="dfine-manifest.json",
        package="src",
    ),
}
SOURCE_BACKENDS: dict[str, SourceKind] = {tree.backend: kind for kind, tree in SOURCE_TREES.items()}


class HubAsset(BaseModel):
    """Native Hub discovery request; resolved provenance uses the actual commit."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    repository: str
    revision: str = "main"
    filename: str = "pytorch_model.bin"
    cache_dir: Path


class AssetCache(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    path: Path
    canonical_url: str
    checksum: str | None = None


class AssetSpec(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    backend: str
    preset: str
    filename: str
    canonical_url: str
    override: str
    revision: str | None = None
    checksum_algorithm: Literal["sha256", "md5"] = "sha256"
    checksum: str | None = None
    kind: Literal["weights"] | SourceKind = "weights"
    access_requirement: str | None = None
    cache_candidates: tuple[Path, ...] = ()
    equivalent_caches: tuple[AssetCache, ...] = ()
    native_cache: Path | None = None
    hub: HubAsset | None = None

    @field_validator("backend", "preset", "filename")
    @classmethod
    def path_component(cls, value: str) -> str:
        if not value or value in {".", ".."} or "/" in value or "\\" in value:
            raise ValueError("Asset path components must be single nonempty names")
        return value

    @property
    def identity(self) -> str:
        selected = (self.canonical_url, self.revision, self.checksum_algorithm, self.checksum)
        return hashlib.sha256(json.dumps(selected).encode()).hexdigest()[:24]


class AssetDerivation(BaseModel):
    """Source bytes and deterministic transformation behind a native checkpoint."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    source_url: str
    source_revision: str
    source_sha256: str
    converter: str
    native_revision: str


class ResolvedAsset(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    canonical_url: str
    path: Path
    content_kind: Literal["file", "source-tree"] = "file"
    sha256: str
    override: str
    revision: str | None = None
    derivation: AssetDerivation | None = None


class PreparationFailure(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    selection: str
    message: str


class PreparationResult(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    fingerprint: str
    locations: tuple[Path, ...] = ()
    assets: tuple[ResolvedAsset, ...] = ()
    failures: tuple[PreparationFailure, ...] = ()
    skipped: bool = False
