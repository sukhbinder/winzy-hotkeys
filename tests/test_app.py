import pytest
from unittest.mock import MagicMock, patch
from winzy_hotkeys.app import AbbreviationManager

@patch("winzy_hotkeys.app.keyboard", MagicMock())
class TestAbbreviationManager:
    def test_post_init(self):
        manager = AbbreviationManager()
        assert manager.hotkey_reload == "control+space+shift"

    def test_read_yaml(self, tmp_path):
        yaml_file = tmp_path / "test.yml"
        yaml_file.write_text("test: this is a test")
        manager = AbbreviationManager(yaml_filename=str(yaml_file))
        data = manager.read_yaml()
        assert data == {"test": "this is a test"}

    def test_register_abbreviations(self):
        manager = AbbreviationManager()
        manager.register_abbreviations()
        assert len(manager.abbreviation_ids) == len(manager.default_data)

    def test_unregister_all_abbreviations(self):
        manager = AbbreviationManager()
        manager.abbreviation_ids = {"omw": 1, "brb": 2}
        manager.unregister_all_abbreviations()
        assert not manager.abbreviation_ids

    def test_load_and_register(self, tmp_path):
        yaml_file = tmp_path / "test.yml"
        yaml_file.write_text("test: this is a test")
        manager = AbbreviationManager(yaml_filename=str(yaml_file))
        manager.load_and_register()
        assert "test" in manager.abbreviations

    def test_reload_abbreviations(self):
        manager = AbbreviationManager()
        manager.reload_abbreviations()
        assert len(manager.abbreviation_ids) > 0
