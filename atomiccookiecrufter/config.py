"""Configuration management for atomiccookiecrufter."""

import json
from pathlib import Path
from typing import Dict, List, Optional, Any
from datetime import datetime

from atomiccookiecrufter.exceptions import ConfigurationError


class Config:
    """Manages atomiccookiecrufter configuration."""
    
    CONFIG_DIR = ".atomiccookiecrufter"
    CONFIG_FILE = "atomiccookiecrufter.json"
    MIRROR_DIR = "mirror"
    
    def __init__(self, repo_root: Path):
        """
        Initialize configuration.
        
        Args:
            repo_root: Path to the repository root directory
        """
        self.repo_root = Path(repo_root).resolve()
        self.config_dir = self.repo_root / self.CONFIG_DIR
        self.config_file = self.config_dir / self.CONFIG_FILE
        self.mirror_dir = self.config_dir / self.MIRROR_DIR
        self._data: Optional[Dict[str, Any]] = None
    
    def exists(self) -> bool:
        """Check if configuration exists."""
        return self.config_file.exists()
    
    def load(self) -> Dict[str, Any]:
        """
        Load configuration from file.
        
        Returns:
            Configuration dictionary
            
        Raises:
            ConfigurationError: If configuration file doesn't exist or is invalid
        """
        if not self.exists():
            raise ConfigurationError(
                f"Configuration file not found: {self.config_file}"
            )
        
        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                self._data = json.load(f)
            return self._data
        except json.JSONDecodeError as e:
            raise ConfigurationError(
                f"Invalid JSON in configuration file: {e}"
            )
        except Exception as e:
            raise ConfigurationError(
                f"Error reading configuration file: {e}"
            )
    
    def save(self, data: Optional[Dict[str, Any]] = None) -> None:
        """
        Save configuration to file.
        
        Args:
            data: Configuration data to save (uses internal data if None)
            
        Raises:
            ConfigurationError: If unable to save configuration
        """
        if data is not None:
            self._data = data
        
        if self._data is None:
            raise ConfigurationError("No configuration data to save")
        
        try:
            self.config_dir.mkdir(parents=True, exist_ok=True)
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self._data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            raise ConfigurationError(
                f"Error writing configuration file: {e}"
            )
    
    def initialize(
        self,
        ignore_patterns: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """
        Initialize a new configuration.
        
        Args:
            ignore_patterns: Patterns to ignore during validation
            
        Returns:
            Initial configuration dictionary
            
        Raises:
            ConfigurationError: If configuration already exists
        """
        if self.exists():
            raise ConfigurationError(
                f"Configuration already exists at {self.config_file}"
            )
        
        default_ignore = [
            ".*",
            "__pycache__",
            "*.pyc",
            "*.pyo",
            "*.pyd",
            ".git",
            ".svn",
            ".hg",
            "node_modules",
            "venv",
            ".venv",
        ]
        
        self._data = {
            "version": "1.0.0",
            "mirror_path": self.MIRROR_DIR,
            "ignore_patterns": ignore_patterns or default_ignore,
            "templates": {}
        }
        
        self.save()
        self.mirror_dir.mkdir(parents=True, exist_ok=True)
        
        return self._data
    
    def add_template(
        self,
        path: str,
        template_url: str,
        commit: str
    ) -> None:
        """
        Add a template configuration.
        
        Args:
            path: Path within repository
            template_url: URL of the cookiecutter template
            commit: Git commit hash of the template
        """
        if self._data is None:
            self.load()
        
        self._data["templates"][path] = {
            "template_url": template_url,
            "commit": commit,
            "last_checked": datetime.utcnow().isoformat() + "Z"
        }
        
        self.save()
    
    def get_template(self, path: str) -> Optional[Dict[str, str]]:
        """
        Get template configuration for a path.
        
        Args:
            path: Path within repository
            
        Returns:
            Template configuration or None if not found
        """
        if self._data is None:
            self.load()
        
        return self._data.get("templates", {}).get(path)
    
    def get_templates(self) -> Dict[str, Dict[str, str]]:
        """
        Get all template configurations.
        
        Returns:
            Dictionary of all template configurations
        """
        if self._data is None:
            self.load()
        
        return self._data.get("templates", {})
    
    def get_ignore_patterns(self) -> List[str]:
        """
        Get ignore patterns.
        
        Returns:
            List of ignore patterns
        """
        if self._data is None:
            self.load()
        
        return self._data.get("ignore_patterns", [])
    
    @property
    def data(self) -> Dict[str, Any]:
        """Get configuration data (loads if not already loaded)."""
        if self._data is None:
            self.load()
        return self._data
