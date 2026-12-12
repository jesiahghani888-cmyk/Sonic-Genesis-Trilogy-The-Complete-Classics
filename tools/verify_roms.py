#!/usr/bin/env python3
"""Verify local ROM inputs against the revisions supported by this project."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path


SUPPORTED_ROMS = {
    "sonic1.bin": "46160baa06362c711c9f1a5017cb7371026444936c8af5e93a78996cf32ff2a6",
    "sonic2.bin": "193bc4064ce0daf27ea9e908ed246d87ec576cc294833badebb590b6ad8e8f6b",
    "sonic3k.bin": "fba0677fde9f76df93f3e98d6310d8af68b9847bde16e253d73cd4dd8134ed23",
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as rom_file:
        for chunk in iter(lambda: rom_file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_rom_directory(rom_dir: Path) -> list[str]:
    errors = []
    for filename, expected_hash in SUPPORTED_ROMS.items():
        path = rom_dir / filename
        if not path.is_file():
            errors.append(f"Missing local ROM input: {path}")
            continue
        try:
            actual_hash = sha256_file(path)
        except OSError as error:
            errors.append(f"Cannot read {path}: {error}")
            continue
        if actual_hash != expected_hash:
            errors.append(
                f"Unsupported ROM revision for {path}: expected SHA-256 "
                f"{expected_hash}, got {actual_hash}"
            )
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check local ROM inputs against supported revisions."
    )
    parser.add_argument(
        "--rom-dir",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "roms",
        help="directory containing sonic1.bin, sonic2.bin, and sonic3k.bin",
    )
    args = parser.parse_args()

    errors = verify_rom_directory(args.rom_dir)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    print(f"Verified all supported local ROM inputs in {args.rom_dir}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
