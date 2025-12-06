# AtomicCookieCrufter - Project Summary

## Executive Overview

**AtomicCookieCrufter** is a Python package that introduces a novel approach to managing cookiecutter templates through a mirror-based metadata storage architecture. The package addresses the limitations of traditional template management tools by centralizing all template-related metadata in a dedicated `.atomiccookiecrufter/` directory.

## Core Innovation: The Mirror Pattern

The fundamental innovation of AtomicCookieCrufter is its **mirror-based architecture**. Unlike cruft, which stores `.cruft.json` files scattered throughout the project, AtomicCookieCrufter maintains a parallel directory structure that mirrors the repository layout but stores all template metadata separately.

### Architecture

```
project-root/
├── .atomiccookiecrufter/
│   ├── atomiccookiecrufter.json    # Central configuration
│   └── mirror/                      # Parallel structure
│       ├── src/
│       │   ├── cookiecutter.json
│       │   └── .cruft.json
│       └── tests/
│           ├── cookiecutter.json
│           └── .cruft.json
├── src/                             # Actual code
└── tests/                           # Actual tests
```

## Key Benefits

### Separation of Concerns
Template metadata is completely isolated from project code, preventing clutter and making version control cleaner.

### Multiple Template Support
Different parts of a project can originate from different templates, each tracked independently in the mirror structure.

### Atomic Validation
The validator ensures that the mirror structure matches the repository structure before any operations, preventing inconsistencies.

### Version Control Friendly
All template-related files are centralized in one directory, making it easy to track changes and manage template metadata.

## Package Structure

### Core Modules

#### `config.py`
Manages the central configuration file (`atomiccookiecrufter.json`), including template tracking, ignore patterns, and metadata persistence.

**Key Features:**
- JSON-based configuration management
- Template registration and retrieval
- Customizable ignore patterns
- Automatic timestamp tracking

#### `mirror.py`
Handles the mirror directory structure, including creation, synchronization, and metadata file management.

**Key Features:**
- Mirror structure creation and maintenance
- `cookiecutter.json` and `.cruft.json` storage
- Path synchronization
- Cleanup of orphaned mirror directories

#### `validator.py`
Validates that the mirror structure matches the repository structure, ensuring consistency.

**Key Features:**
- Structure comparison between mirror and repository
- Ignore pattern application
- Detailed validation reporting
- Missing file detection

#### `cli.py`
Provides the command-line interface for all operations.

**Commands:**
- `init` - Initialize configuration
- `validate` - Validate mirror structure
- `link` - Link a path to a template
- `check` - Show template status
- `info` - Display configuration details
- `update` - Update from templates (placeholder)

#### `exceptions.py`
Defines custom exception hierarchy for clear error handling.

**Exceptions:**
- `AtomicCookieCrufterError` - Base exception
- `ConfigurationError` - Configuration issues
- `MirrorValidationError` - Validation failures
- `TemplateNotFoundError` - Missing templates
- `MirrorStructureError` - Structure mismatches

## Configuration Format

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
            "template_url": "https://github.com/example/template",
            "commit": "abc123def456",
            "last_checked": "2024-01-15T10:30:00Z"
        }
    }
}
```

## Usage Workflow

### 1. Initialize
```bash
cd your-project
atomiccookiecrufter init
```

Creates the `.atomiccookiecrufter/` directory and configuration file.

### 2. Link Templates
```bash
atomiccookiecrufter link src https://github.com/example/python-template --commit abc123
```

Associates a directory with a cookiecutter template.

### 3. Validate
```bash
atomiccookiecrufter validate
```

Ensures mirror and repository structures are synchronized.

### 4. Check Status
```bash
atomiccookiecrufter check
```

Shows all configured templates and their metadata.

### 5. Update (Future)
```bash
atomiccookiecrufter update src
```

Updates the specified path from its template (functionality to be implemented).

## Technical Specifications

### Requirements
- **Python:** 3.8 or higher
- **Dependencies:** click >= 8.0.0
- **Platform:** Cross-platform (Windows, Mac, Linux)

### Package Metadata
- **Name:** atomiccookiecrufter
- **Version:** 0.1.0
- **License:** MIT
- **Entry Point:** `atomiccookiecrufter` command

### Testing
- **Framework:** pytest
- **Coverage:** pytest-cov
- **Test Suite:** Comprehensive tests for configuration module
- **Fixtures:** Uses tmp_path for isolated testing

## Design Decisions

### Why Mirror-Based?

Traditional approaches like cruft store metadata files directly in the project structure. This has several drawbacks:

1. **Clutter:** Metadata files mixed with project code
2. **Complexity:** Hard to track multiple templates
3. **Conflicts:** Metadata can conflict with project files

The mirror-based approach solves these issues by:

1. **Centralization:** All metadata in one place
2. **Clarity:** Clear separation between code and metadata
3. **Flexibility:** Easy to manage multiple templates
4. **Atomicity:** Validate before applying changes

### Why JSON Configuration?

JSON was chosen for configuration because:
- Human-readable and editable
- Standard Python library support
- Easy to parse and validate
- Compatible with version control

### Why Click for CLI?

Click provides:
- Intuitive command structure
- Built-in help generation
- Easy parameter validation
- Colored output support
- Context management

## Comparison with Existing Tools

### vs. Cookiecutter
- **Cookiecutter:** One-time project generation
- **AtomicCookieCrufter:** Ongoing template management with metadata tracking

### vs. Cruft
- **Cruft:** Scattered `.cruft.json` files in project
- **AtomicCookieCrufter:** Centralized mirror-based metadata storage

### vs. Copier
- **Copier:** Different template format and approach
- **AtomicCookieCrufter:** Compatible with cookiecutter templates, adds mirror architecture

## Future Roadmap

### Phase 1 (Current - v0.1.0)
- ✅ Core configuration management
- ✅ Mirror structure creation
- ✅ Validation system
- ✅ CLI interface
- ✅ Basic commands (init, validate, link, check, info)

### Phase 2 (v0.2.0)
- ⏳ Template update functionality
- ⏳ Remote template update checking
- ⏳ Diff visualization

### Phase 3 (v0.3.0)
- ⏳ Interactive conflict resolution
- ⏳ GitHub Actions integration
- ⏳ Template discovery

### Phase 4 (v1.0.0)
- ⏳ Template composition and merging
- ⏳ Multiple template sources
- ⏳ Advanced validation rules
- ⏳ Plugin system

## Package Contents

### Source Files
- `atomiccookiecrufter/__init__.py` - Package initialization
- `atomiccookiecrufter/config.py` - Configuration management (5.8 KB)
- `atomiccookiecrufter/mirror.py` - Mirror management (5.6 KB)
- `atomiccookiecrufter/validator.py` - Validation logic (7.0 KB)
- `atomiccookiecrufter/cli.py` - Command-line interface (10.4 KB)
- `atomiccookiecrufter/exceptions.py` - Custom exceptions (648 B)

### Tests
- `tests/__init__.py` - Test package initialization
- `tests/test_config.py` - Configuration tests (4.1 KB)

### Documentation
- `README.md` - Comprehensive user guide (7.4 KB)
- `CHANGELOG.md` - Version history (1.6 KB)
- `CONTRIBUTING.md` - Contribution guidelines (2.9 KB)
- `LICENSE` - MIT License (1.1 KB)

### Configuration
- `pyproject.toml` - Package metadata and build configuration (2.6 KB)
- `setup.py` - Backward compatibility setup (260 B)
- `MANIFEST.in` - Package data inclusion rules (187 B)
- `.gitignore` - Git ignore patterns (1.3 KB)

### Total Package Size
**19 KB compressed** (51.7 KB uncompressed)

## Installation Instructions

### From Source (Current)
```bash
# Extract the zip file
unzip atomiccookiecrufter.zip
cd atomiccookiecrufter

# Install the package
pip install .

# Or install in development mode
pip install -e ".[dev]"
```

### From PyPI (Future)
```bash
pip install atomiccookiecrufter
```

## Development Setup

```bash
# Clone/extract the package
cd atomiccookiecrufter

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install with dev dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Format code
black atomiccookiecrufter tests

# Type check
mypy atomiccookiecrufter
```

## Key Insights from Research

### From Cookiecutter
- Template-based project generation
- Jinja2 templating engine
- `cookiecutter.json` for variable definitions
- Cross-platform compatibility

### From Cruft
- Keeping projects in sync with templates
- `.cruft.json` metadata storage
- Template update mechanism
- Merge conflict handling

### From Presentation (Alexander Frenzel)
- Problem: One-time generation leaves projects out of sync
- Solution: Track template metadata and enable updates
- Challenge: Managing conflicts between template and custom code
- Automation: CI/CD integration for automatic updates

## Design Philosophy

AtomicCookieCrufter follows these principles:

1. **Separation of Concerns:** Keep template metadata separate from project code
2. **Explicit over Implicit:** Clear configuration and validation
3. **Fail Fast:** Validate before making changes
4. **User-Friendly:** Clear error messages and helpful output
5. **Extensible:** Designed for future enhancements

## Conclusion

AtomicCookieCrufter provides a fresh approach to template management by introducing the mirror pattern. This architecture offers better organization, clearer separation of concerns, and more flexibility than traditional approaches. The package is ready for initial use and has a clear roadmap for future enhancements.

The package is fully functional for:
- Initializing configuration
- Linking paths to templates
- Validating mirror structure
- Managing template metadata

Future versions will add the critical update functionality, making it a complete solution for maintaining projects in sync with their templates.

---

**Package Status:** Ready for GitHub publication
**Version:** 0.1.0
**License:** MIT
**Python Support:** 3.8+
**Package Size:** 19 KB (compressed)
