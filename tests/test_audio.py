import unittest

from buscaminas.audio import AUDIO_ROOT, MANIFEST_PATH, list_audio_assets, validate_audio_environment


class AudioEnvironmentTest(unittest.TestCase):
    def test_audio_directories_and_manifest_exist(self) -> None:
        self.assertTrue(AUDIO_ROOT.exists())
        self.assertTrue((AUDIO_ROOT / "music").exists())
        self.assertTrue((AUDIO_ROOT / "sfx").exists())
        self.assertTrue(MANIFEST_PATH.exists())

    def test_manifest_declares_initial_audio_assets(self) -> None:
        asset_names = {asset.name for asset in list_audio_assets()}

        self.assertIn("menu_theme", asset_names)
        self.assertIn("click", asset_names)
        self.assertIn("flag", asset_names)
        self.assertIn("mine", asset_names)
        self.assertIn("win", asset_names)

    def test_audio_environment_is_valid(self) -> None:
        self.assertEqual(validate_audio_environment(), [])
