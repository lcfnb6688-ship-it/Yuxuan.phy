#!/usr/bin/env python3
"""Extract image blobs embedded in an EasyEDA Pro .epro2 file."""
from __future__ import annotations

import argparse
import base64
import json
from pathlib import Path
from zipfile import ZipFile


def safe_name(name: str) -> str:
    return Path(name.replace("\\", "/")).name


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)

    decoder = json.JSONDecoder()
    count = 0
    with ZipFile(args.project) as archive:
        document = next(
            (name for name in archive.namelist() if name.endswith(".epru")), None
        )
        if document is None:
            raise SystemExit("No .epru document found")
        for line in archive.read(document).decode("utf-8-sig").splitlines():
            if "||" not in line:
                continue
            header, body = line.split("||", 1)
            head = json.loads(header)
            if head.get("type") != "BLOB" or not body.strip("| "):
                continue
            value, _ = decoder.raw_decode(body)
            content = value.get("content", "")
            if "," not in content:
                continue
            raw = base64.b64decode(content.split(",", 1)[1])
            target = args.output / safe_name(value.get("filename", f"image-{count}.bin"))
            target.write_bytes(raw)
            print(target, len(raw))
            count += 1
    print("images", count)


if __name__ == "__main__":
    main()
