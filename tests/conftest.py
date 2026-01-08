"""Pytest configuration for kCheatSheet test suite."""

from pathlib import Path

import pytest


@pytest.fixture
def repo_root() -> Path:
    """Return the repository root directory."""
    return Path(__file__).parent.parent


@pytest.fixture
def docs_dir(repo_root: Path) -> Path:
    """Return the docs/ directory path."""
    return repo_root / "docs"


@pytest.fixture
def mkdocs_config(repo_root: Path) -> Path:
    """Return the mkdocs.yml configuration file path."""
    return repo_root / "mkdocs.yml"


@pytest.fixture
def site_dir(repo_root: Path) -> Path:
    """Return the site/ build output directory path."""
    return repo_root / "site"


@pytest.fixture
def images_dir(docs_dir: Path) -> Path:
    """Return the docs/images/ directory path."""
    return docs_dir / "images"
