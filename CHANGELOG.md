# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Planned
- Template update functionality
- Remote template update checking
- Interactive conflict resolution
- GitHub Actions integration
- Template discovery for existing projects
- Diff visualization

## [0.1.0] - 2024-12-06

### Added
- Initial release of atomiccookiecrufter
- Core configuration management with `.atomiccookiecrufter/` directory
- Mirror-based metadata storage architecture
- `init` command to initialize configuration
- `validate` command to validate mirror structure
- `link` command to link paths to templates
- `check` command to show template status
- `info` command to display configuration details
- `update` command placeholder (functionality coming soon)
- Comprehensive ignore patterns support
- Custom exception hierarchy
- Full test suite for configuration module
- MIT License
- Comprehensive README with usage examples
- Package metadata and PyPI configuration

### Features
- Separation of template metadata from project code
- Support for multiple templates in different project paths
- Atomic validation before applying updates
- Version control friendly centralized configuration
- Cross-platform support (Windows, Mac, Linux)
- Python 3.8+ compatibility

[Unreleased]: https://github.com/yourusername/atomiccookiecrufter/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/yourusername/atomiccookiecrufter/releases/tag/v0.1.0
