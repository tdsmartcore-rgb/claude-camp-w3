import json
import os
import pytest
from config_manager import load_config, save_config, display_config, validate_value, modify_config


# ─────────────────────────────────────────
# Fixtures（pre-test setup）
# ─────────────────────────────────────────

@pytest.fixture
def temp_config_file(tmp_path):
    """creat a temporary config.json file, automatically deleted after testing"""
    config_file = tmp_path / "config.json"
    config_data = {
        "theme": "light",
        "language": "en",
        "font_size": 14
    }
    config_file.write_text(json.dumps(config_data, indent=4))
    return str(config_file)

@pytest.fixture
def sample_config():
    """return a standard configuration dictionary for testing"""
    return {
        "theme": "light",
        "language": "en",
        "font_size": 14
    }


# ─────────────────────────────────────────
# test save_config()
# ─────────────────────────────────────────

def test_save_config_creates_file(tmp_path, sample_config):
    """test save_config creates the file correctly"""
    file_path = str(tmp_path / "config.json")
    save_config(file_path, sample_config)
    assert os.path.exists(file_path)

def test_save_config_correct_content(tmp_path, sample_config):
    """test save_config writes the correct content"""
    file_path = str(tmp_path / "config.json")
    save_config(file_path, sample_config)

    with open(file_path, "r", encoding="utf-8") as f:
        saved = json.load(f)

    assert saved == sample_config


# ─────────────────────────────────────────
# test load_config()
# ─────────────────────────────────────────

def test_load_config_normal(temp_config_file, sample_config):
    """test normal loading of config file"""
    config = load_config(temp_config_file)
    assert config == sample_config

def test_load_config_file_not_exist(tmp_path):
    """test when file does not exist, automatically create default configuration"""
    file_path = str(tmp_path / "nonexistent.json")
    config = load_config(file_path)

    # should return default configuration
    assert "theme" in config
    assert "language" in config
    assert "font_size" in config
    # default file should be created
    assert os.path.exists(file_path)

def test_load_config_empty_file(tmp_path):
    """test when file is empty, automatically reset to default configuration"""
    file_path = str(tmp_path / "config.json")
    # create an empty file
    open(file_path, "w").close()

    config = load_config(file_path)
    assert "theme" in config
    assert "font_size" in config


# ─────────────────────────────────────────
# test display_config()
# ─────────────────────────────────────────

def test_display_config_output(sample_config, capsys):
    """test display_config outputs the correct content"""
    display_config(sample_config)
    captured = capsys.readouterr()  

    assert "Theme" in captured.out
    assert "Language" in captured.out
    assert "Font Size" in captured.out
    assert "light" in captured.out
    assert "14" in captured.out


# ─────────────────────────────────────────
# test validate_value()
# ─────────────────────────────────────────

class TestValidateTheme:
    def test_valid_theme_light(self):
        assert validate_value("theme", "light") == True

    def test_valid_theme_dark(self):
        assert validate_value("theme", "dark") == True

    def test_valid_theme_system(self):
        assert validate_value("theme", "system") == True

    def test_invalid_theme(self):
        assert validate_value("theme", "pink") == False


class TestValidateLanguage:
    def test_valid_language_en(self):
        assert validate_value("language", "en") == True

    def test_valid_language_zhcn(self):
        assert validate_value("language", "zh-CN") == True

    def test_invalid_language(self):
        assert validate_value("language", "chinese") == False


class TestValidateFontSize:
    def test_valid_font_size(self):
        assert validate_value("font_size", "16") == True

    def test_font_size_min_boundary(self):
        assert validate_value("font_size", "8") == True    

    def test_font_size_max_boundary(self):
        assert validate_value("font_size", "32") == True   

    def test_font_size_too_small(self):
        assert validate_value("font_size", "7") == False

    def test_font_size_too_large(self):
        assert validate_value("font_size", "99") == False

    def test_font_size_not_integer(self):
        assert validate_value("font_size", "abc") == False

    def test_font_size_float(self):
        assert validate_value("font_size", "12.5") == False


class TestValidateUnknownKey:
    def test_unknown_key(self):
        assert validate_value("color", "red") == False


# ─────────────────────────────────────────
# test modify_config()
# ─────────────────────────────────────────

def test_modify_config_valid(temp_config_file, sample_config, monkeypatch):
    """test valid modification"""
    
    inputs = iter(["theme", "dark"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    updated = modify_config(temp_config_file, sample_config)
    assert updated["theme"] == "dark"

def test_modify_config_invalid_key(temp_config_file, sample_config, monkeypatch):
    """test invalid key, configuration remains unchanged"""
    inputs = iter(["color", "red"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    
    updated = modify_config(temp_config_file, sample_config)
    assert updated == sample_config     

def test_modify_config_invalid_value(temp_config_file, sample_config, monkeypatch):
    """test invalid value, configuration remains unchanged"""
    inputs = iter(["font_size", "999"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    updated = modify_config(temp_config_file, sample_config)
    assert updated["font_size"] == 14   

def test_modify_config_font_size_saved_as_int(temp_config_file, sample_config, monkeypatch):
    """test font_size modification is saved as an integer"""
    inputs = iter(["font_size", "20"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    updated = modify_config(temp_config_file, sample_config)
    assert updated["font_size"] == 20
    assert isinstance(updated["font_size"], int)    