# Presentation Notes: Stay in sync with your cookiecutter

## Slide 1: Title Slide
- Title: "Stay in sync with your COOKIECUTTER"
- Author: Alexander Frenzel (alexander.frenzel@wolt.com)
- Date: June 9th, 2021
- Presentation about keeping projects synchronized with cookiecutter templates

## Slide 2: About Alex
- @escaped
- Alexander Frenzel
- Python Developer
- alexander.frenzel@wolt.com
- Content & Personalisation
- Enjoys climbing & bouldering 🧗

## Slide 3: Cookiecutter Definition
"A command-line utility that creates projects from cookiecutters (project templates), e.g. creating a Python package project from a Python package project template."
Source: https://github.com/cookiecutter/cookiecutter

## Slide 4: Active community
(Shows GitHub stats/activity)

## Slide 5: Let's see it in action
(Demo slide)

## Slides 6-10: How does it work?
(Technical explanation slides)

## Slide 3: Cookiecutter Details (from speaker notes)
"A command-line utility that creates projects from cookiecutters (project templates), e.g. creating a Python package project from a Python package project template."
https://github.com/cookiecutter/cookiecutter

Key points:
- Written in Python
- Works on Windows, Mac, Linux
- Project templates can be in any programming format
- Create standardized project definitions
- Use as baseline to create new projects
- Adopt previous project
- It saves time
- Central place to define how a project should be structured

## Slide 4: Active Community
Shows GitHub search results for cookiecutter with 5,629 repository results
- Main cookiecutter repository
- Various cookiecutter templates like django, pypackage
- Community activity graph showing Jul 14, 2013 - Jul 4, 2021
- Active development and usage

Note: Presentation has 60 total slides

## Slide 6: Backup slide (Demo terminal)
Shows terminal with ~/projects directory
Speaker notes mention:
- Questionnaire
- Variables are used to customize the generated project
- Default values are in square brackets

## Video Summary: Stay in sync with your cookiecutter template

**Important Note:** The term "atomiccookiecrufter" is NOT mentioned in the presentation. The video discusses Cookiecutter and Cruft as separate tools.

### Cookiecutter
- Command-line utility that generates new projects from predefined templates
- One-time operation - no ongoing link to original template after creation
- Useful for creating standardized starting points

### Cruft
- Solves the problem of keeping projects in sync with their original Cookiecutter template
- Fully compatible with Cookiecutter templates but adds update mechanism
- When creating with `cruft create`, stores metadata in `.cruft.json` file:
  - Template location
  - Specific commit hash used
- `cruft update` command:
  - Checks for new commits in template
  - Calculates difference between old and new template versions
  - Applies changes to existing project
  - Creates merge conflict markers if conflicts exist
- Can be automated with CI/CD (GitHub Actions) to auto-generate PRs with template updates

### Key Workflow
1. Create project with `cruft create` (stores .cruft.json with template metadata)
2. Develop project with custom code
3. Template gets updated
4. Run `cruft update` to pull in template changes
5. Resolve any merge conflicts manually
6. Keep all projects synchronized with latest boilerplate
