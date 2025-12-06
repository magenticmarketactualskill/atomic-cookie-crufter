"""Tests for configuration module."""

import json
import pytest
from pathlib import Path
from atomiccookiecrufter.config import Config
from atomiccookiecrufter.exceptions import ConfigurationError


def test_config_initialization(tmp_path):
    """Test configuration initialization."""
    config = Config(tmp_path)
    
    assert config.repo_root == tmp_path
    assert config.config_dir == tmp_path / ".atomiccookiecrufter"
    assert config.config_file == tmp_path / ".atomiccookiecrufter" / "atomiccookiecrufter.json"
    assert config.mirror_dir == tmp_path / ".atomiccookiecrufter" / "mirror"


def test_config_exists_false(tmp_path):
    """Test config exists returns False when config doesn't exist."""
    config = Config(tmp_path)
    assert not config.exists()


def test_config_initialize(tmp_path):
    """Test configuration initialization creates files."""
    config = Config(tmp_path)
    data = config.initialize()
    
    assert config.exists()
    assert config.config_file.exists()
    assert config.mirror_dir.exists()
    assert "version" in data
    assert "mirror_path" in data
    assert "ignore_patterns" in data
    assert "templates" in data


def test_config_initialize_already_exists(tmp_path):
    """Test initialization fails if config already exists."""
    config = Config(tmp_path)
    config.initialize()
    
    with pytest.raises(ConfigurationError):
        config.initialize()


def test_config_load(tmp_path):
    """Test loading configuration."""
    config = Config(tmp_path)
    config.initialize()
    
    loaded_data = config.load()
    assert "version" in loaded_data
    assert loaded_data["version"] == "1.0.0"


def test_config_load_not_exists(tmp_path):
    """Test loading non-existent configuration raises error."""
    config = Config(tmp_path)
    
    with pytest.raises(ConfigurationError):
        config.load()


def test_config_save(tmp_path):
    """Test saving configuration."""
    config = Config(tmp_path)
    test_data = {
        "version": "1.0.0",
        "test_key": "test_value"
    }
    
    config.save(test_data)
    
    assert config.config_file.exists()
    with open(config.config_file, 'r') as f:
        saved_data = json.load(f)
    
    assert saved_data["test_key"] == "test_value"


def test_config_add_template(tmp_path):
    """Test adding a template."""
    config = Config(tmp_path)
    config.initialize()
    
    config.add_template(
        "src",
        "https://github.com/example/template",
        "abc123"
    )
    
    template = config.get_template("src")
    assert template is not None
    assert template["template_url"] == "https://github.com/example/template"
    assert template["commit"] == "abc123"
    assert "last_checked" in template


def test_config_get_template_not_found(tmp_path):
    """Test getting non-existent template returns None."""
    config = Config(tmp_path)
    config.initialize()
    
    template = config.get_template("nonexistent")
    assert template is None


def test_config_get_templates(tmp_path):
    """Test getting all templates."""
    config = Config(tmp_path)
    config.initialize()
    
    config.add_template("src", "https://github.com/example/template1", "abc123")
    config.add_template("tests", "https://github.com/example/template2", "def456")
    
    templates = config.get_templates()
    assert len(templates) == 2
    assert "src" in templates
    assert "tests" in templates


def test_config_get_ignore_patterns(tmp_path):
    """Test getting ignore patterns."""
    config = Config(tmp_path)
    config.initialize()
    
    patterns = config.get_ignore_patterns()
    assert isinstance(patterns, list)
    assert ".*" in patterns
    assert "__pycache__" in patterns


def test_config_custom_ignore_patterns(tmp_path):
    """Test initialization with custom ignore patterns."""
    config = Config(tmp_path)
    custom_patterns = ["*.tmp", "build/"]
    
    config.initialize(ignore_patterns=custom_patterns)
    
    patterns = config.get_ignore_patterns()
    assert patterns == custom_patterns
