# Cruft Documentation Notes

## Overview
**cruft** allows you to maintain all the necessary boilerplate for packaging and building projects separate from the code you intentionally write. Fully compatible with existing Cookiecutter templates.

## Tagline
"Fight Back Against the Boilerplate Monster!"

## Key Concept
Many project template utilities exist that automate the copying and pasting of code to create new projects. However, once created, most leave you with that copy-and-pasted code to manage through the life of your project.

**cruft is different.** It automates the creation of new projects like the others, but then it also helps you to manage the boilerplate through the life of the project. cruft makes sure your code stays in-sync with the template it came from for you.

## Key Features

### 1. Cookiecutter Compatible
cruft utilizes Cookiecutter as its template expansion engine. Meaning it retains full compatibility with all existing Cookiecutter templates.

### 2. Template Validation
cruft can quickly validate whether or not a project is using the latest version of a template using `cruft check`. This check can easily be added to CI pipelines to ensure your projects stay in-sync.

### 3. Automatic Template Updates
cruft automates the process of updating code to match the latest version of a template, making it easy to utilize template improvements across many projects.

## Main Commands (from TOC)
- Creating a New Project
- Updating a Project
- Updating Values of Template Variables
- Update Variables via the Command Line
- Update Variables via a Cruft File
- Checking a Project
- Linking an Existing Project
- Compute the diff
- Automating updates with GitHub Actions

## Badges/Stats
- Version: 2.16.0
- Stars: 1.5k
- Forks: 103
- PyPI package available
- Django-forge v2.16.0
- Run tests: passing
- codecov: 100%
- code_style: black
- MIT license
- Downloads: 5M

## .cruft.json File

The `.cruft.json` file is created when a project is generated with cruft. It contains:
- The git hash of the template used
- The template variables specified
- Optional skip section for files that should not be updated

Example structure:
```json
{
    "template": "https://github.com/timothycrosley/cookiecutter-python",
    "commit": "8a65a360d51250221193ed0ec5ed292e72b32b0b",
    "skip": [
        "cruft/__init__.py",
        "tests"
    ],
    ...
}
```

Skip files can also be specified in `pyproject.toml`:
```toml
[tool.cruft]
skip = ["cruft/__init__.py", "tests"]
```

Glob patterns are supported for skip: `{ "skip": [ "*/init.py", "tests/" ], ... }`

## Key Commands

- `cruft create PROJECT_URL` - Create a new project from a cookiecutter template
- `cruft update` - Update an existing project with template changes
- `cruft check` - Check if project is up-to-date with template (returns exit code 1 if out-of-date)
- `cruft link TEMPLATE_REPOSITORY` - Link an existing project to its template
- `cruft diff` - Show differences between local project and template
- `cruft update --variables-to-update '{ "var": "value" }'` - Update template variables
- `cruft update --variables-to-update-file path/to/new-cruft.json` - Update variables from file

## Cookiecutter Repository Information

**GitHub:** https://github.com/cookiecutter/cookiecutter
**Stars:** 24.4k
**Forks:** 2.2k
**Contributors:** 297
**Language:** Python (98.5%)

### Key Features
- Cross-Platform: Supports Windows, Mac, and Linux
- User-Friendly: No Python knowledge required
- Versatile: Compatible with Python 3.8 to 3.12
- Multi-Language Support: Use templates in any language or markup format

### Installation
```bash
# pipx is strongly recommended
pipx install cookiecutter

# Or install in Python user directory
python -m pip install --user cookiecutter
```

### Usage Examples
```bash
# Use a GitHub template (gh prefix for brevity)
pipx run cookiecutter gh:audreyfeldroy/cookiecutter-pypackage

# Use a local template
pipx run cookiecutter cookiecutter-pypackage/
```

### For Template Creators
- Utilize unlimited directory nesting
- Employ Jinja2 for all templating needs
- Define template variables easily with `cookiecutter.json`

### Repository Structure
- `.github/` - GitHub configuration
- `cookiecutter/` - Main package code
- `docs/` - Documentation
- `logo/` - Logo assets
- `tests/` - Test suite
- `cookiecutter.json` - Template variable definitions
