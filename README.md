# AtomicCookieCrufter

**Atomic template management for cookiecutter projects with mirror-based metadata storage.**

AtomicCookieCrufter provides a novel approach to managing cookiecutter templates by introducing a centralized configuration system using a dedicated `.atomiccookiecrufter/` directory with a mirror-based architecture.

## 🎯 Key Concept

Unlike traditional cruft which stores `.cruft.json` in the project root, atomiccookiecrufter introduces the **mirror pattern**: it maintains a parallel directory structure (`.atomiccookiecrufter/mirror/`) that mirrors your repository structure. This enables:

- **Separation of concerns**: Template metadata is isolated from project code
- **Multiple template tracking**: Different parts of your project can come from different templates
- **Atomic updates**: Changes can be validated before being applied to the main codebase
- **Version control friendly**: All template metadata is centralized in one place

## 📁 Directory Structure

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

## 🚀 Installation

### From Source

```bash
# Clone the repository
git clone https://github.com/yourusername/atomiccookiecrufter.git
cd atomiccookiecrufter

# Install in development mode
pip install -e .

# Or install with development dependencies
pip install -e ".[dev]"
```

### From PyPI (when published)

```bash
pip install atomiccookiecrufter
```

## 📖 Usage

### Initialize in a Repository

```bash
cd your-project
atomiccookiecrufter init
```

This creates:
- `.atomiccookiecrufter/atomiccookiecrufter.json` - Main configuration
- `.atomiccookiecrufter/mirror/` - Mirror directory

### Link a Path to a Template

```bash
atomiccookiecrufter link src https://github.com/example/python-package-template --commit abc123
```

This:
- Adds the template to configuration
- Creates mirror structure for the path
- Stores template metadata in the mirror

### Validate Mirror Structure

```bash
atomiccookiecrufter validate
```

This validates that:
- Mirror structure matches repository structure
- All tracked paths exist in both mirror and repository
- Required metadata files are present

### Check Template Status

```bash
atomiccookiecrufter check
```

Shows all configured templates and their status.

### Show Configuration Info

```bash
atomiccookiecrufter info
```

Displays detailed information about the current configuration.

### Update from Templates (Coming Soon)

```bash
# Update specific path
atomiccookiecrufter update src

# Update all paths
atomiccookiecrufter update
```

## 🔧 Configuration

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
        }
    }
}
```

### Ignore Patterns

By default, atomiccookiecrufter ignores:
- Files starting with `.` (dotfiles)
- `__pycache__` directories
- Python bytecode files (`.pyc`, `.pyo`, `.pyd`)
- Version control directories (`.git`, `.svn`, `.hg`)
- Common virtual environment directories (`venv`, `.venv`, `node_modules`)

You can add custom ignore patterns during initialization:

```bash
atomiccookiecrufter init --ignore "*.tmp" --ignore "build/"
```

## 🎓 How It Works

### The Mirror Pattern

1. **Repository Structure**: Your actual project files live in the repository root
2. **Mirror Structure**: The `.atomiccookiecrufter/mirror/` directory contains a parallel structure
3. **Metadata Storage**: Template-related files (`cookiecutter.json`, `.cruft.json`) are stored exclusively in the mirror
4. **Validation**: The validator ensures mirror and repository structures stay synchronized

### Validation Process

The validator:
1. Reads `.atomiccookiecrufter/atomiccookiecrufter.json`
2. Traverses `.atomiccookiecrufter/mirror/` directory
3. For each path in mirror, verifies corresponding path exists in repository
4. Ignores files starting with `.` (dotfiles)
5. Reports any mismatches

### Why This Approach?

**Traditional cruft** stores `.cruft.json` in the project root, which:
- Mixes template metadata with project code
- Makes it harder to track multiple templates
- Can clutter the repository

**AtomicCookieCrufter** uses a mirror-based approach, which:
- Keeps all template metadata in one place
- Allows different parts of the project to use different templates
- Provides atomic validation before applying updates
- Makes it easier to manage complex multi-template projects

## 🛠️ Development

### Setup Development Environment

```bash
# Clone the repository
git clone https://github.com/yourusername/atomiccookiecrufter.git
cd atomiccookiecrufter

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode with dev dependencies
pip install -e ".[dev]"
```

### Run Tests

```bash
pytest
```

### Code Formatting

```bash
black atomiccookiecrufter tests
```

### Type Checking

```bash
mypy atomiccookiecrufter
```

## 📋 Requirements

- Python 3.8 or higher
- click >= 8.0.0

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

AtomicCookieCrufter is inspired by:
- [Cookiecutter](https://github.com/cookiecutter/cookiecutter) - The original project template tool
- [Cruft](https://github.com/cruft/cruft) - For keeping projects in sync with templates

## 📚 Related Projects

- [Cookiecutter](https://github.com/cookiecutter/cookiecutter) - Create projects from templates
- [Cruft](https://github.com/cruft/cruft) - Keep projects in sync with templates
- [Copier](https://github.com/copier-org/copier) - Another template management tool

## 🔮 Roadmap

- [ ] Implement template update functionality
- [ ] Add support for checking template updates from remote
- [ ] Interactive conflict resolution
- [ ] GitHub Actions integration
- [ ] Template discovery for existing projects
- [ ] Diff visualization before applying updates
- [ ] Support for multiple template sources
- [ ] Template composition and merging

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/atomiccookiecrufter/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/atomiccookiecrufter/discussions)

## 🌟 Star History

If you find this project useful, please consider giving it a star on GitHub!

---

**Made with ❤️ by the AtomicCookieCrufter community**
