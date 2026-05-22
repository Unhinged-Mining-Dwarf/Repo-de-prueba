from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
AUDIO_ROOT = PROJECT_ROOT / "assets" / "audio"
MANIFEST_PATH = AUDIO_ROOT / "audio_manifest.json"


@dataclass(frozen=True)
class AudioAsset:
    name: str
    group: str
    file: Path
    description: str


def load_audio_manifest() -> dict[str, dict[str, dict[str, str]]]:
    with MANIFEST_PATH.open(encoding="utf-8") as manifest_file:
        return json.load(manifest_file)


def list_audio_assets() -> list[AudioAsset]:
    manifest = load_audio_manifest()
    assets: list[AudioAsset] = []

    for group, entries in manifest.items():
        for name, metadata in entries.items():
            assets.append(
                AudioAsset(
                    name=name,
                    group=group,
                    file=AUDIO_ROOT / metadata["file"],
                    description=metadata["description"],
                )
            )

    return assets


def validate_audio_environment() -> list[str]:
    problems: list[str] = []

    if not AUDIO_ROOT.exists():
        problems.append(f"No existe el directorio de audio: {AUDIO_ROOT}")

    if not MANIFEST_PATH.exists():
        problems.append(f"No existe el manifiesto de audio: {MANIFEST_PATH}")
        return problems

    manifest = load_audio_manifest()
    for required_group in ("music", "sfx"):
        if required_group not in manifest:
            problems.append(f"Falta el grupo de audio: {required_group}")

    for asset in list_audio_assets():
        if asset.file.suffix.lower() not in {".ogg", ".wav", ".mp3"}:
            problems.append(f"Formato no esperado para {asset.name}: {asset.file.name}")

    return problems
