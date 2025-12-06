# AtomicCookieCrufter Design Specification

## Overview

**atomiccookiecrufter** is a Python package that provides a novel approach to managing cookiecutter templates and cruft metadata. Unlike traditional cruft which stores `.cruft.json` in the project root, atomiccookiecrufter introduces a centralized configuration approach using a dedicated `.atomiccookiecrufter/` directory.

## Core Concept

The key innovation is the **mirror** pattern: atomiccookiecrufter maintains a parallel directory structure (`.atomiccookiecrufter/mirror/`) that mirrors the actual repository structure. This allows for:

1. **Separation of concerns**: Template metadata is isolated from project code
2. **Multiple template tracking**: Different parts of the project can come from different templates
3. **Atomic updates**: Changes can be validated before being applied to the main codebase
4. **Version control friendly**: All template metadata is in one place

## Directory Structure

```
project-root/
├── .atomiccookiecrufter/
│   ├── atomiccookiecrufter.json    # Main configuration file
│   └── mirror/                      # Mirror of repo structure
│       ├── src/
│       │   ├── cookiecutter.json   # Template metadata for src/
│       │   └── .cruft.json         # Cruft metadata for src/
│       ├── tests/
│       │   ├── cookiecutter.json
│       │   └── .cruft.json
│       └── docs/
│           ├── cookiecutter.json
│           └── .cruft.json
├── src/                             # Actual project code
├── tests/
└── docs/
```

## Configuration File Format

### atomiccookiecrufter.json

```json
{
    "version": "1.0.0",
    "mirror_path": "mirror",
    "ignore_patterns": [
        ".*",
        "__pycache__",
        "*.pyc",
        ".git"
    ],
    "templates": {
        "src": {
            "template_url": "https://github.com/example/python-package-template",
            "commit": "abc123def456",
            "last_checked": "2024-01-15T10:30:00Z"
        },
        "tests": {
            "template_url": "https://github.com/example/pytest-template",
            "commit": "def456abc789",
            "last_checked": "2024-01-15T10:30:00Z"
        }
    }
}
```

## Key Features

### 1. Mirror Validation
The package validates that the mirror directory structure matches the actual repository structure (excluding files starting with `.`).

### 2. Template Metadata Storage
- `cookiecutter.json` files are stored exclusively in mirror folders
- `.cruft.json` files are stored exclusively in mirror folders
- This keeps the main repository clean

### 3. Atomic Operations
All template-related operations work through the mirror:
1. Check for updates in mirror
2. Validate changes
3. Apply to main repository
4. Update mirror metadata

## Core Commands

### `atomiccookiecrufter init`
Initialize a new atomiccookiecrufter configuration in an existing project.

### `atomiccookiecrufter validate`
Validate that the mirror matches the repository structure (excluding dotfiles).

### `atomiccookiecrufter check`
Check if any templates have updates available.

### `atomiccookiecrufter update [path]`
Update a specific path or all paths from their templates.

### `atomiccookiecrufter link <path> <template-url>`
Link a directory path to a cookiecutter template.

## Implementation Requirements

### Core Module: `atomiccookiecrufter/`
- `__init__.py` - Package initialization
- `config.py` - Configuration file handling
- `mirror.py` - Mirror management and validation
- `validator.py` - Structure validation logic
- `cli.py` - Command-line interface
- `exceptions.py` - Custom exceptions

### Validation Logic

The validator must:
1. Read `.atomiccookiecrufter/atomiccookiecrufter.json`
2. Traverse `.atomiccookiecrufter/mirror/` directory
3. For each path in mirror, verify corresponding path exists in repo root
4. Ignore files starting with `.` (dotfiles)
5. Report any mismatches

### Mirror Management

The mirror manager must:
1. Create mirror structure matching repo structure
2. Store `cookiecutter.json` and `.cruft.json` in appropriate mirror locations
3. Keep mirror synchronized with repo structure
4. Handle file additions, deletions, and moves

## Dependencies

- Python 3.8+
- `cookiecutter` - For template expansion
- `cruft` - For compatibility with cruft metadata
- `click` - For CLI interface
- `pydantic` - For configuration validation
- `pathlib` - For path operations (stdlib)
- `json` - For JSON handling (stdlib)

## Package Metadata

- **Name**: atomiccookiecrufter
- **Version**: 0.1.0
- **Author**: Based on concepts from cookiecutter and cruft
- **License**: MIT
- **Python Requires**: >=3.8
- **Description**: Atomic template management for cookiecutter projects with mirror-based metadata storage

## Testing Strategy

1. **Unit Tests**: Test individual components (config, mirror, validator)
2. **Integration Tests**: Test full workflows (init, validate, update)
3. **Fixture Projects**: Create sample projects for testing validation logic

## Future Enhancements

1. **Multi-template merging**: Support for overlapping templates
2. **Conflict resolution**: Interactive conflict resolution UI
3. **CI/CD integration**: GitHub Actions workflow templates
4. **Template discovery**: Auto-detect potential templates for existing code
5. **Diff visualization**: Show changes before applying updates
