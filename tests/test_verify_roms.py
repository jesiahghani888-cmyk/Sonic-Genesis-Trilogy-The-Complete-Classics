import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from tools.verify_roms import SUPPORTED_ROMS, sha256_file, verify_rom_directory


ROOT = Path(__file__).resolve().parents[1]


class VerifyRomsTests(unittest.TestCase):
    def test_hashes_file_contents(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "sample.bin"
            path.write_bytes(b"sample ROM bytes")
            self.assertEqual(
                sha256_file(path),
                hashlib.sha256(b"sample ROM bytes").hexdigest(),
            )

    def test_reports_missing_inputs(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            errors = verify_rom_directory(Path(temp_dir))
        self.assertEqual(len(errors), len(SUPPORTED_ROMS))
        self.assertTrue(all("Missing local ROM input" in error for error in errors))

    def test_rejects_mismatched_revision(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            rom_dir = Path(temp_dir)
            (rom_dir / "sonic1.bin").write_bytes(b"not the supported ROM")
            errors = verify_rom_directory(rom_dir)
        self.assertTrue(any("Unsupported ROM revision" in error for error in errors))


class StoryManifestTests(unittest.TestCase):
    def test_manifest_covers_all_zones_and_character_configurations(self) -> None:
        manifest_path = ROOT / "data" / "story_mode.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        zones = [zone for game in manifest["games"] for zone in game["zones"]]

        self.assertEqual(len(manifest["games"]), 3)
        self.assertEqual(len(zones), 32)
        self.assertEqual(len(zones), len(set(zones)))
        self.assertEqual(len(manifest["playable_character_configurations"]), 7)
        self.assertEqual(len(manifest["planned_features"]), 20)


if __name__ == "__main__":
    unittest.main()
