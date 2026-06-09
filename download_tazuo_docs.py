#!/usr/bin/env python3
"""Download files from the PlayTazUO/TazUO GitHub repo into assistantdocs/."""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

REPO = "PlayTazUO/TazUO"
BRANCH = "dev"
SOURCE_DIRS = [
    "src/ClassicUO.Client/LegionScripting/docs",
    "src/ClassicUO.Client/LegionScripting/ApiClasses",
]
OUTPUT_BASE = Path("assistantdocs")


def fetch_json(url: str) -> dict:
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "download_tazuo_docs.py",
        },
    )
    with urllib.request.urlopen(request) as response:
        return json.load(response)


def download_bytes(url: str) -> bytes:
    request = urllib.request.Request(
        url, headers={"User-Agent": "download_tazuo_docs.py"})
    with urllib.request.urlopen(request) as response:
        return response.read()


def build_tree() -> list[dict]:
    url = f"https://api.github.com/repos/{REPO}/git/trees/{BRANCH}?recursive=1"
    data = fetch_json(url)
    if "tree" not in data:
        raise RuntimeError(f"Unexpected GitHub response: {data}")
    return data["tree"]


def should_download(path: str, source_dirs: list[str]) -> bool:
    return any(path.startswith(source.rstrip("/")) for source in source_dirs)


def destination_path(source_path: str, preserve_structure: bool) -> Path:
    for source_dir in SOURCE_DIRS:
        if source_path.startswith(source_dir.rstrip("/")):
            relative = source_path[len(source_dir) :].lstrip("/")
            if preserve_structure:
                return OUTPUT_BASE / source_dir.split("/")[-1] / relative
            return OUTPUT_BASE / Path(source_path).name
    raise ValueError(f"Unknown source path: {source_path}")


def write_file(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Download files from TazUO LegionScripting docs and ApiClasses into assistantdocs/."
    )
    parser.add_argument(
        "--preserve-structure",
        action="store_true",
        help="Keep the source directory structure under assistantdocs/ (default).",
    )
    parser.add_argument(
        "--flatten",
        action="store_true",
        help="Save all files directly into assistantdocs/ by filename only.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    preserve_structure = False

    print(f"Downloading files from {REPO}@{BRANCH}")
    tree = build_tree()

    files = [item for item in tree if item.get("type") == "blob" and should_download(item["path"], SOURCE_DIRS)]
    if not files:
        print("No files found to download.")
        return 1

    downloaded = 0
    skipped = 0
    for item in files:
        source_path = item["path"]
        dest_path = destination_path(source_path, preserve_structure)
        raw_url = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/{source_path}"

        try:
            content = download_bytes(raw_url)
            write_file(dest_path, content)
            print(f"Saved: {dest_path}")
            downloaded += 1
        except urllib.error.HTTPError as exc:
            print(f"Failed: {source_path} -> {exc.code} {exc.reason}")
            skipped += 1
        except Exception as exc:
            print(f"ERROR: {source_path}: {exc}")
            skipped += 1

    print(f"\nDownloaded {downloaded} files, skipped {skipped} files.")
    return 0 if downloaded else 1


if __name__ == "__main__":
    raise SystemExit(main())
