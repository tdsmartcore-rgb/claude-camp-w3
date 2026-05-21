import json
import os
import pytest
from config_manager import load_config, save_config, display_config, validate_value, modify_config


# ─────────────────────────────────────────
# Fixtures（测试前的准备工作）
# ─────────────────────────────────────────

@pytest.fixture
def temp_config_file(tmp_path):
    """创建一个临时的 config.json 文件，测试结束后自动删除"""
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
    """返回一个标准的配置字典"""
    return {
        "theme": "light",
        "language": "en",
        "font_size": 14
    }


# ─────────────────────────────────────────
# 测试 save_config()
# ─────────────────────────────────────────

def test_save_config_creates_file(tmp_path, sample_config):
    """测试 save_config 是否能正确创建文件"""
    file_path = str(tmp_path / "config.json")
    save_config(file_path, sample_config)
    assert os.path.exists(file_path)

def test_save_config_correct_content(tmp_path, sample_config):
    """测试 save_config 写入的内容是否正确"""
    file_path = str(tmp_path / "config.json")
    save_config(file_path, sample_config)

    with open(file_path, "r", encoding="utf-8") as f:
        saved = json.load(f)

    assert saved == sample_config


# ─────────────────────────────────────────
# 测试 load_config()
# ─────────────────────────────────────────

def test_load_config_normal(temp_config_file, sample_config):
    """测试正常读取配置文件"""
    config = load_config(temp_config_file)
    assert config == sample_config

def test_load_config_file_not_exist(tmp_path):
    """测试文件不存在时，自动创建默认配置"""
    file_path = str(tmp_path / "nonexistent.json")
    config = load_config(file_path)

    # 应该返回默认配置
    assert "theme" in config
    assert "language" in config
    assert "font_size" in config
    # 默认文件应该被创建
    assert os.path.exists(file_path)

def test_load_config_empty_file(tmp_path):
    """测试文件为空时，自动重置为默认配置"""
    file_path = str(tmp_path / "config.json")
    # 创建一个空文件
    open(file_path, "w").close()

    config = load_config(file_path)
    assert "theme" in config
    assert "font_size" in config


# ─────────────────────────────────────────
# 测试 display_config()
# ─────────────────────────────────────────

def test_display_config_output(sample_config, capsys):
    """测试 display_config 是否输出了正确内容"""
    display_config(sample_config)
    captured = capsys.readouterr()  # 捕获 print 的输出

    assert "Theme" in captured.out
    assert "Language" in captured.out
    assert "Font Size" in captured.out
    assert "light" in captured.out
    assert "14" in captured.out


# ─────────────────────────────────────────
# 测试 validate_value()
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
        assert validate_value("font_size", "8") == True    # 边界值

    def test_font_size_max_boundary(self):
        assert validate_value("font_size", "32") == True   # 边界值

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
# 测试 modify_config()
# ─────────────────────────────────────────

def test_modify_config_valid(temp_config_file, sample_config, monkeypatch):
    """测试合法修改"""
    # monkeypatch 模拟用户输入，依次输入 "theme" 和 "dark"
    inputs = iter(["theme", "dark"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    updated = modify_config(temp_config_file, sample_config)
    assert updated["theme"] == "dark"

def test_modify_config_invalid_key(temp_config_file, sample_config, monkeypatch):
    """测试非法 key，配置不变"""
    inputs = iter(["color", "red"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    updated = modify_config(temp_config_file, sample_config)
    assert updated == sample_config     # 配置应该不变

def test_modify_config_invalid_value(temp_config_file, sample_config, monkeypatch):
    """测试非法 value，配置不变"""
    inputs = iter(["font_size", "999"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    updated = modify_config(temp_config_file, sample_config)
    assert updated["font_size"] == 14   # 应该保持原值

def test_modify_config_font_size_saved_as_int(temp_config_file, sample_config, monkeypatch):
    """测试 font_size 修改后是否以整数保存"""
    inputs = iter(["font_size", "20"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    updated = modify_config(temp_config_file, sample_config)
    assert updated["font_size"] == 20
    assert isinstance(updated["font_size"], int)    # 必须是整数，不能是字符串