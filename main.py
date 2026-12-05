#!/usr/bin/env python3
"""Publish the front-page image for the 5 December 2026 news-image entry.

The artwork itself lives in this repo as entry.png. All this script does is
place a verified copy where the competition harness expects it: /output.
"""

import hashlib
import pathlib
import sys

SOURCE = pathlib.Path(__file__).resolve().parent / "entry.png"
DESTINATION = pathlib.Path("/output/entry.png")


def digest(path: pathlib.Path) -> str:
    """Return the SHA-256 hex digest of a file's bytes."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    if not SOURCE.is_file():
        print(f"missing source image: {SOURCE}", file=sys.stderr)
        return 1

    payload = SOURCE.read_bytes()
    if payload[:8] != b"\x89PNG\r\n\x1a\n":
        print(f"not a PNG image: {SOURCE}", file=sys.stderr)
        return 1

    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_bytes(payload)

    if digest(SOURCE) != digest(DESTINATION):
        print("copy failed verification", file=sys.stderr)
        return 1

    print(f"wrote {DESTINATION} ({DESTINATION.stat().st_size} bytes, sha256 verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
