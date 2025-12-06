"""Validation logic for atomiccookiecrufter."""

import fnmatch
from pathlib import Path
from typing import List, Tuple, Set

from atomiccookiecrufter.config import Config
from atomiccookiecrufter.mirror import MirrorManager
from atomiccookiecrufter.exceptions import MirrorValidationError, MirrorStructureError


class ValidationResult:
    """Result of a validation operation."""
    
    def __init__(self):
        self.is_valid = True
        self.errors: List[str] = []
        self.warnings: List[str] = []
        self.missing_in_repo: List[str] = []
        self.missing_in_mirror: List[str] = []
    
    def add_error(self, message: str) -> None:
        """Add an error message."""
        self.errors.append(message)
        self.is_valid = False
    
    def add_warning(self, message: str) -> None:
        """Add a warning message."""
        self.warnings.append(message)
    
    def __str__(self) -> str:
        """String representation of validation result."""
        lines = []
        
        if self.is_valid:
            lines.append("✓ Validation passed")
        else:
            lines.append("✗ Validation failed")
        
        if self.errors:
            lines.append("\nErrors:")
            for error in self.errors:
                lines.append(f"  - {error}")
        
        if self.warnings:
            lines.append("\nWarnings:")
            for warning in self.warnings:
                lines.append(f"  - {warning}")
        
        if self.missing_in_repo:
            lines.append("\nMissing in repository:")
            for path in self.missing_in_repo:
                lines.append(f"  - {path}")
        
        if self.missing_in_mirror:
            lines.append("\nMissing in mirror:")
            for path in self.missing_in_mirror:
                lines.append(f"  - {path}")
        
        return "\n".join(lines)


class Validator:
    """Validates mirror structure against repository."""
    
    def __init__(self, config: Config, mirror_manager: MirrorManager):
        """
        Initialize validator.
        
        Args:
            config: Configuration instance
            mirror_manager: Mirror manager instance
        """
        self.config = config
        self.mirror = mirror_manager
    
    def should_ignore(self, path: Path) -> bool:
        """
        Check if a path should be ignored based on ignore patterns.
        
        Args:
            path: Path to check
            
        Returns:
            True if path should be ignored
        """
        ignore_patterns = self.config.get_ignore_patterns()
        path_str = str(path)
        
        # Always ignore files starting with .
        if path.name.startswith('.'):
            return True
        
        # Check against ignore patterns
        for pattern in ignore_patterns:
            if fnmatch.fnmatch(path_str, pattern):
                return True
            if fnmatch.fnmatch(path.name, pattern):
                return True
        
        return False
    
    def get_repo_structure(self) -> Set[Path]:
        """
        Get repository directory structure (excluding ignored paths).
        
        Returns:
            Set of relative paths in repository
        """
        structure = set()
        
        for item in self.config.repo_root.rglob("*"):
            if item.is_dir():
                rel_path = item.relative_to(self.config.repo_root)
                
                # Skip the config directory itself
                if str(rel_path).startswith(self.config.CONFIG_DIR):
                    continue
                
                # Skip ignored paths
                if self.should_ignore(rel_path):
                    continue
                
                structure.add(rel_path)
        
        return structure
    
    def get_mirror_structure(self) -> Set[Path]:
        """
        Get mirror directory structure.
        
        Returns:
            Set of relative paths in mirror
        """
        return set(self.mirror.get_mirror_paths())
    
    def validate_structure(self) -> ValidationResult:
        """
        Validate that mirror structure matches repository structure.
        
        Returns:
            ValidationResult with details of any mismatches
        """
        result = ValidationResult()
        
        # Check if configuration exists
        if not self.config.exists():
            result.add_error(
                f"Configuration not found at {self.config.config_file}"
            )
            return result
        
        # Load configuration
        try:
            self.config.load()
        except Exception as e:
            result.add_error(f"Failed to load configuration: {e}")
            return result
        
        # Get structures
        repo_structure = self.get_repo_structure()
        mirror_structure = self.get_mirror_structure()
        
        # Find paths in mirror but not in repo
        missing_in_repo = mirror_structure - repo_structure
        
        # Find tracked template paths in repo but not in mirror
        tracked_paths = set(
            Path(path) for path in self.config.get_templates().keys()
        )
        missing_in_mirror = tracked_paths - mirror_structure
        
        # Report missing paths
        for path in missing_in_repo:
            result.missing_in_repo.append(str(path))
            result.add_error(
                f"Path exists in mirror but not in repository: {path}"
            )
        
        for path in missing_in_mirror:
            result.missing_in_mirror.append(str(path))
            result.add_error(
                f"Tracked path exists in repository but not in mirror: {path}"
            )
        
        # Validate that tracked paths have required metadata files
        for path_str, template_info in self.config.get_templates().items():
            path = Path(path_str)
            
            # Check if cookiecutter.json exists in mirror
            cookiecutter_data = self.mirror.load_cookiecutter_json(path_str)
            if cookiecutter_data is None:
                result.add_warning(
                    f"Missing cookiecutter.json in mirror for: {path}"
                )
            
            # Check if .cruft.json exists in mirror
            cruft_data = self.mirror.load_cruft_json(path_str)
            if cruft_data is None:
                result.add_warning(
                    f"Missing .cruft.json in mirror for: {path}"
                )
        
        return result
    
    def validate(self) -> Tuple[bool, str]:
        """
        Validate mirror against repository.
        
        Returns:
            Tuple of (is_valid, message)
            
        Raises:
            MirrorValidationError: If validation fails critically
        """
        result = self.validate_structure()
        
        if not result.is_valid:
            return False, str(result)
        
        return True, str(result)
