"""Command-line interface for atomiccookiecrufter."""

import sys
import click
from pathlib import Path
from typing import Optional

from atomiccookiecrufter import __version__
from atomiccookiecrufter.config import Config
from atomiccookiecrufter.mirror import MirrorManager
from atomiccookiecrufter.validator import Validator
from atomiccookiecrufter.exceptions import (
    AtomicCookieCrufterError,
    ConfigurationError,
    MirrorValidationError,
)


def get_repo_root() -> Path:
    """Get repository root (current directory)."""
    return Path.cwd()


@click.group()
@click.version_option(version=__version__, prog_name="atomiccookiecrufter")
@click.pass_context
def cli(ctx):
    """
    AtomicCookieCrufter - Atomic template management for cookiecutter projects.
    
    Manages cookiecutter templates with mirror-based metadata storage.
    """
    ctx.ensure_object(dict)
    ctx.obj['repo_root'] = get_repo_root()


@cli.command()
@click.option(
    '--ignore',
    multiple=True,
    help='Additional patterns to ignore (can be specified multiple times)'
)
@click.pass_context
def init(ctx, ignore):
    """Initialize atomiccookiecrufter in the current repository."""
    repo_root = ctx.obj['repo_root']
    
    try:
        config = Config(repo_root)
        
        if config.exists():
            click.echo(
                click.style(
                    f"✗ Configuration already exists at {config.config_file}",
                    fg='red'
                )
            )
            sys.exit(1)
        
        ignore_patterns = list(ignore) if ignore else None
        config.initialize(ignore_patterns=ignore_patterns)
        
        click.echo(
            click.style(
                f"✓ Initialized atomiccookiecrufter at {config.config_dir}",
                fg='green'
            )
        )
        click.echo(f"  Configuration: {config.config_file}")
        click.echo(f"  Mirror: {config.mirror_dir}")
        
    except ConfigurationError as e:
        click.echo(click.style(f"✗ Configuration error: {e}", fg='red'))
        sys.exit(1)
    except Exception as e:
        click.echo(click.style(f"✗ Unexpected error: {e}", fg='red'))
        sys.exit(1)


@cli.command()
@click.option(
    '--verbose',
    '-v',
    is_flag=True,
    help='Show detailed validation information'
)
@click.pass_context
def validate(ctx, verbose):
    """Validate that mirror matches repository structure."""
    repo_root = ctx.obj['repo_root']
    
    try:
        config = Config(repo_root)
        
        if not config.exists():
            click.echo(
                click.style(
                    f"✗ Configuration not found. Run 'atomiccookiecrufter init' first.",
                    fg='red'
                )
            )
            sys.exit(1)
        
        mirror = MirrorManager(config)
        validator = Validator(config, mirror)
        
        is_valid, message = validator.validate()
        
        if is_valid:
            click.echo(click.style("✓ Validation passed", fg='green'))
            if verbose:
                click.echo(message)
        else:
            click.echo(click.style("✗ Validation failed", fg='red'))
            click.echo(message)
            sys.exit(1)
        
    except AtomicCookieCrufterError as e:
        click.echo(click.style(f"✗ Error: {e}", fg='red'))
        sys.exit(1)
    except Exception as e:
        click.echo(click.style(f"✗ Unexpected error: {e}", fg='red'))
        sys.exit(1)


@cli.command()
@click.argument('path')
@click.argument('template_url')
@click.option(
    '--commit',
    default='HEAD',
    help='Git commit hash of the template (default: HEAD)'
)
@click.pass_context
def link(ctx, path, template_url, commit):
    """
    Link a directory path to a cookiecutter template.
    
    PATH: Relative path within repository to link
    TEMPLATE_URL: URL of the cookiecutter template
    """
    repo_root = ctx.obj['repo_root']
    
    try:
        config = Config(repo_root)
        
        if not config.exists():
            click.echo(
                click.style(
                    f"✗ Configuration not found. Run 'atomiccookiecrufter init' first.",
                    fg='red'
                )
            )
            sys.exit(1)
        
        # Verify path exists in repository
        full_path = repo_root / path
        if not full_path.exists():
            click.echo(
                click.style(
                    f"✗ Path does not exist in repository: {path}",
                    fg='red'
                )
            )
            sys.exit(1)
        
        # Add template to configuration
        config.add_template(path, template_url, commit)
        
        # Create mirror structure
        mirror = MirrorManager(config)
        mirror.create_mirror_structure(path)
        
        click.echo(
            click.style(
                f"✓ Linked {path} to {template_url}",
                fg='green'
            )
        )
        click.echo(f"  Commit: {commit}")
        
    except AtomicCookieCrufterError as e:
        click.echo(click.style(f"✗ Error: {e}", fg='red'))
        sys.exit(1)
    except Exception as e:
        click.echo(click.style(f"✗ Unexpected error: {e}", fg='red'))
        sys.exit(1)


@cli.command()
@click.pass_context
def check(ctx):
    """Check if any templates have updates available."""
    repo_root = ctx.obj['repo_root']
    
    try:
        config = Config(repo_root)
        
        if not config.exists():
            click.echo(
                click.style(
                    f"✗ Configuration not found. Run 'atomiccookiecrufter init' first.",
                    fg='red'
                )
            )
            sys.exit(1)
        
        templates = config.get_templates()
        
        if not templates:
            click.echo("No templates configured.")
            return
        
        click.echo("Configured templates:")
        for path, info in templates.items():
            click.echo(f"\n  Path: {path}")
            click.echo(f"  Template: {info['template_url']}")
            click.echo(f"  Commit: {info['commit']}")
            click.echo(f"  Last checked: {info.get('last_checked', 'Never')}")
        
        click.echo(
            click.style(
                "\n⚠ Template update checking not yet implemented.",
                fg='yellow'
            )
        )
        
    except AtomicCookieCrufterError as e:
        click.echo(click.style(f"✗ Error: {e}", fg='red'))
        sys.exit(1)
    except Exception as e:
        click.echo(click.style(f"✗ Unexpected error: {e}", fg='red'))
        sys.exit(1)


@cli.command()
@click.argument('path', required=False)
@click.pass_context
def update(ctx, path):
    """
    Update project from template.
    
    PATH: Specific path to update (optional, updates all if not specified)
    """
    repo_root = ctx.obj['repo_root']
    
    try:
        config = Config(repo_root)
        
        if not config.exists():
            click.echo(
                click.style(
                    f"✗ Configuration not found. Run 'atomiccookiecrufter init' first.",
                    fg='red'
                )
            )
            sys.exit(1)
        
        if path:
            template = config.get_template(path)
            if not template:
                click.echo(
                    click.style(
                        f"✗ No template configured for path: {path}",
                        fg='red'
                    )
                )
                sys.exit(1)
            
            click.echo(f"Would update: {path}")
        else:
            templates = config.get_templates()
            if not templates:
                click.echo("No templates configured.")
                return
            
            click.echo("Would update all templates:")
            for template_path in templates.keys():
                click.echo(f"  - {template_path}")
        
        click.echo(
            click.style(
                "\n⚠ Template update functionality not yet implemented.",
                fg='yellow'
            )
        )
        
    except AtomicCookieCrufterError as e:
        click.echo(click.style(f"✗ Error: {e}", fg='red'))
        sys.exit(1)
    except Exception as e:
        click.echo(click.style(f"✗ Unexpected error: {e}", fg='red'))
        sys.exit(1)


@cli.command()
@click.pass_context
def info(ctx):
    """Show information about the current configuration."""
    repo_root = ctx.obj['repo_root']
    
    try:
        config = Config(repo_root)
        
        if not config.exists():
            click.echo(
                click.style(
                    f"✗ Configuration not found. Run 'atomiccookiecrufter init' first.",
                    fg='red'
                )
            )
            sys.exit(1)
        
        data = config.load()
        
        click.echo(click.style("AtomicCookieCrufter Configuration", fg='cyan', bold=True))
        click.echo(f"\nRepository: {repo_root}")
        click.echo(f"Config file: {config.config_file}")
        click.echo(f"Mirror directory: {config.mirror_dir}")
        click.echo(f"\nVersion: {data.get('version', 'unknown')}")
        click.echo(f"Mirror path: {data.get('mirror_path', 'unknown')}")
        
        ignore_patterns = data.get('ignore_patterns', [])
        click.echo(f"\nIgnore patterns ({len(ignore_patterns)}):")
        for pattern in ignore_patterns[:5]:
            click.echo(f"  - {pattern}")
        if len(ignore_patterns) > 5:
            click.echo(f"  ... and {len(ignore_patterns) - 5} more")
        
        templates = data.get('templates', {})
        click.echo(f"\nTemplates ({len(templates)}):")
        for path, info in templates.items():
            click.echo(f"  - {path}")
            click.echo(f"    URL: {info.get('template_url', 'unknown')}")
            click.echo(f"    Commit: {info.get('commit', 'unknown')}")
        
    except AtomicCookieCrufterError as e:
        click.echo(click.style(f"✗ Error: {e}", fg='red'))
        sys.exit(1)
    except Exception as e:
        click.echo(click.style(f"✗ Unexpected error: {e}", fg='red'))
        sys.exit(1)


def main():
    """Main entry point for CLI."""
    cli(obj={})


if __name__ == '__main__':
    main()
