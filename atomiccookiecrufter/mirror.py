"""Mirror management for atomiccookiecrufter."""

import json
import shutil
from pathlib import Path
from typing import Dict, List, Optional, Any

from atomiccookiecrufter.config import Config
from atomiccookiecrufter.exceptions import MirrorValidationError


class MirrorManager:
    """Manages the mirror directory structure."""
    
    def __init__(self, config: Config):
        """
        Initialize mirror manager.
        
        Args:
            config: Configuration instance
        """
        self.config = config
        self.mirror_root = config.mirror_dir
    
    def create_mirror_structure(self, rel_path: str) -> Path:
        """
        Create mirror directory structure for a given path.
        
        Args:
            rel_path: Relative path from repository root
            
        Returns:
            Path to the created mirror directory
        """
        mirror_path = self.mirror_root / rel_path
        mirror_path.mkdir(parents=True, exist_ok=True)
        return mirror_path
    
    def save_cookiecutter_json(
        self,
        rel_path: str,
        data: Dict[str, Any]
    ) -> None:
        """
        Save cookiecutter.json to mirror.
        
        Args:
            rel_path: Relative path from repository root
            data: Cookiecutter configuration data
        """
        mirror_path = self.create_mirror_structure(rel_path)
        cookiecutter_file = mirror_path / "cookiecutter.json"
        
        with open(cookiecutter_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def save_cruft_json(
        self,
        rel_path: str,
        data: Dict[str, Any]
    ) -> None:
        """
        Save .cruft.json to mirror.
        
        Args:
            rel_path: Relative path from repository root
            data: Cruft metadata
        """
        mirror_path = self.create_mirror_structure(rel_path)
        cruft_file = mirror_path / ".cruft.json"
        
        with open(cruft_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def load_cookiecutter_json(self, rel_path: str) -> Optional[Dict[str, Any]]:
        """
        Load cookiecutter.json from mirror.
        
        Args:
            rel_path: Relative path from repository root
            
        Returns:
            Cookiecutter configuration or None if not found
        """
        cookiecutter_file = self.mirror_root / rel_path / "cookiecutter.json"
        
        if not cookiecutter_file.exists():
            return None
        
        with open(cookiecutter_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def load_cruft_json(self, rel_path: str) -> Optional[Dict[str, Any]]:
        """
        Load .cruft.json from mirror.
        
        Args:
            rel_path: Relative path from repository root
            
        Returns:
            Cruft metadata or None if not found
        """
        cruft_file = self.mirror_root / rel_path / ".cruft.json"
        
        if not cruft_file.exists():
            return None
        
        with open(cruft_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def get_mirror_paths(self) -> List[Path]:
        """
        Get all paths in the mirror directory.
        
        Returns:
            List of paths in mirror (relative to mirror root)
        """
        if not self.mirror_root.exists():
            return []
        
        paths = []
        for item in self.mirror_root.rglob("*"):
            if item.is_dir():
                rel_path = item.relative_to(self.mirror_root)
                # Skip hidden directories
                if not any(part.startswith('.') for part in rel_path.parts):
                    paths.append(rel_path)
        
        return paths
    
    def remove_mirror_path(self, rel_path: str) -> None:
        """
        Remove a path from the mirror.
        
        Args:
            rel_path: Relative path from repository root
        """
        mirror_path = self.mirror_root / rel_path
        
        if mirror_path.exists():
            if mirror_path.is_dir():
                shutil.rmtree(mirror_path)
            else:
                mirror_path.unlink()
    
    def sync_structure(self) -> None:
        """
        Synchronize mirror structure with repository structure.
        
        This ensures that directories in the mirror exist in the repository
        and vice versa (for tracked paths).
        """
        # Get all directories in repository (excluding dotfiles)
        repo_dirs = set()
        for item in self.config.repo_root.rglob("*"):
            if item.is_dir():
                rel_path = item.relative_to(self.config.repo_root)
                # Skip hidden directories and the config directory
                if not any(part.startswith('.') for part in rel_path.parts):
                    if not str(rel_path).startswith(self.config.CONFIG_DIR):
                        repo_dirs.add(rel_path)
        
        # Get all directories in mirror
        mirror_dirs = set(self.get_mirror_paths())
        
        # Remove mirror directories that don't exist in repo
        for mirror_dir in mirror_dirs:
            if mirror_dir not in repo_dirs:
                # Check if this is a tracked template path
                template = self.config.get_template(str(mirror_dir))
                if template is None:
                    # Not tracked, safe to remove
                    self.remove_mirror_path(str(mirror_dir))
