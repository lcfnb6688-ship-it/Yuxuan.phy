#!/usr/bin/env python3
"""Build a GitHub source archive without modifying any manufacturing files."""
from __future__ import annotations

import hashlib
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
TARGET = DIST / "NFC-ColorCard-v1.0.0-source.zip"
EXCLUDED_PARTS = {".git", "dist", "__pycache__", ".venv", "venv"}
EXCLUDED_SUFFIXES = {".pyc", ".tmp", ".bak", ".log"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def included(path: Path) -> bool:
    return (
        not any(part in EXCLUDED_PARTS for part in path.parts)
        and path.suffix.lower() not in EXCLUDED_SUFFIXES
    )


def main() -> None:
    DIST.mkdir(parents=True, exist_ok=True)
    with ZipFile(TARGET, "w", ZIP_DEFLATED) as archive:
        for path in sorted(ROOT.rglob("*")):
            if not path.is_file() or not included(path.relative_to(ROOT)):
                continue
            archive.write(path, Path("NFC-ColorCard") / path.relative_to(ROOT))
    print(TARGET)
    print("sha256", sha256(TARGET))
    print("bytes", TARGET.stat().st_size)


if __name__ == "__main__":
    main()
