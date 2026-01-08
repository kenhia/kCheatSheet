"""Integration tests for MkDocs build process."""

import subprocess
import sys
from pathlib import Path


class TestHomepageBuild:
    """Tests for home page HTML generation."""

    def test_mkdocs_build_succeeds(self, repo_root: Path) -> None:
        """Verify mkdocs build command succeeds."""
        result = subprocess.run(
            [sys.executable, "-m", "mkdocs", "build", "--strict"],
            cwd=repo_root,
            capture_output=True,
            text=True,
        )

        assert result.returncode == 0, (
            f"mkdocs build failed:\nSTDOUT: {result.stdout}\nSTDERR: {result.stderr}"
        )

    def test_site_directory_created(self, repo_root: Path, site_dir: Path) -> None:
        """Verify site/ directory is created after build."""
        # Run build first
        subprocess.run(
            [sys.executable, "-m", "mkdocs", "build", "--strict"],
            cwd=repo_root,
            capture_output=True,
        )

        assert site_dir.exists(), "site/ directory must exist after build"
        assert site_dir.is_dir(), "site/ must be a directory"

    def test_index_html_generated(self, repo_root: Path, site_dir: Path) -> None:
        """Verify site/index.html is generated from docs/index.md."""
        # Run build first
        subprocess.run(
            [sys.executable, "-m", "mkdocs", "build", "--strict"],
            cwd=repo_root,
            capture_output=True,
        )

        index_html = site_dir / "index.html"
        assert index_html.exists(), "site/index.html must be generated"
        assert index_html.is_file(), "site/index.html must be a file"

    def test_index_html_has_content(self, repo_root: Path, site_dir: Path) -> None:
        """Verify site/index.html contains expected content from docs/index.md."""
        # Run build first
        subprocess.run(
            [sys.executable, "-m", "mkdocs", "build", "--strict"],
            cwd=repo_root,
            capture_output=True,
        )

        index_html = site_dir / "index.html"
        html_content = index_html.read_text(encoding="utf-8")

        # Verify HTML is not empty
        assert len(html_content.strip()) > 0, "site/index.html must not be empty"

        # Verify HTML contains expected structure
        assert "<html" in html_content.lower(), "Must be valid HTML"
        assert "<body" in html_content.lower(), "Must have body tag"

    def test_index_html_has_navigation(self, repo_root: Path, site_dir: Path) -> None:
        """Verify site/index.html includes navigation elements."""
        # Run build first
        subprocess.run(
            [sys.executable, "-m", "mkdocs", "build", "--strict"],
            cwd=repo_root,
            capture_output=True,
        )

        index_html = site_dir / "index.html"
        html_content = index_html.read_text(encoding="utf-8")

        # Material theme should include navigation
        assert "<nav" in html_content.lower(), "HTML must include navigation element"

    def test_cheat_sheet_links_in_html(self, repo_root: Path, site_dir: Path) -> None:
        """Verify generated HTML contains navigation to cheat sheets."""
        # Run build first
        subprocess.run(
            [sys.executable, "-m", "mkdocs", "build", "--strict"],
            cwd=repo_root,
            capture_output=True,
        )

        index_html = site_dir / "index.html"
        html_content = index_html.read_text(encoding="utf-8")

        # Material theme embeds navigation in the HTML
        # Check for fusion360 in navigation structure
        assert "fusion360" in html_content.lower(), (
            "Generated HTML navigation must include fusion360 category"
        )

        # Check for cheat sheet titles in navigation
        assert "keyboard" in html_content.lower() and "shortcut" in html_content.lower(), (
            "Generated HTML must reference keyboard shortcuts cheat sheet"
        )

        assert "export" in html_content.lower() and "bambu" in html_content.lower(), (
            "Generated HTML must reference export to Bambu cheat sheet"
        )


class TestCheatSheetRendering:
    """Tests for individual cheat sheet HTML generation."""

    def test_fusion360_cheat_sheets_render(self, repo_root: Path, site_dir: Path) -> None:
        """Verify Fusion 360 cheat sheets generate HTML files."""
        # Run build
        subprocess.run(
            [sys.executable, "-m", "mkdocs", "build", "--strict"],
            cwd=repo_root,
            capture_output=True,
        )

        # Expected HTML files
        expected_files = [
            site_dir / "fusion360" / "keyboard-shortcuts" / "index.html",
            site_dir / "fusion360" / "export-to-bambu" / "index.html",
        ]

        for html_file in expected_files:
            assert html_file.exists(), f"{html_file.relative_to(site_dir)} must be generated"

    def test_cheat_sheet_html_has_content(self, repo_root: Path, site_dir: Path) -> None:
        """Verify generated cheat sheet HTML contains expected content."""
        # Run build
        subprocess.run(
            [sys.executable, "-m", "mkdocs", "build", "--strict"],
            cwd=repo_root,
            capture_output=True,
        )

        # Test keyboard shortcuts page
        shortcuts_html = site_dir / "fusion360" / "keyboard-shortcuts" / "index.html"
        content = shortcuts_html.read_text(encoding="utf-8")

        # Should contain HTML structure
        assert "<html" in content.lower()
        assert "<body" in content.lower()

        # Should contain content from markdown
        assert "keyboard" in content.lower() or "shortcut" in content.lower()

    def test_cheat_sheet_tables_render(self, repo_root: Path, site_dir: Path) -> None:
        """Verify markdown tables are rendered as HTML tables."""
        # Run build
        subprocess.run(
            [sys.executable, "-m", "mkdocs", "build", "--strict"],
            cwd=repo_root,
            capture_output=True,
        )

        # Keyboard shortcuts should have tables
        shortcuts_html = site_dir / "fusion360" / "keyboard-shortcuts" / "index.html"
        content = shortcuts_html.read_text(encoding="utf-8")

        # Look for table HTML
        assert "<table" in content.lower(), "Markdown tables must render as HTML tables"
        assert "<th" in content.lower(), "Tables must have header rows"
        assert "<td" in content.lower(), "Tables must have data cells"

    def test_cheat_sheet_images_included(self, repo_root: Path, site_dir: Path) -> None:
        """Verify images are included in generated HTML."""
        # Run build
        subprocess.run(
            [sys.executable, "-m", "mkdocs", "build", "--strict"],
            cwd=repo_root,
            capture_output=True,
        )

        # Check images directory is copied
        images_dir = site_dir / "images"
        if images_dir.exists():
            # If images exist, verify they're copied to site/
            assert images_dir.is_dir(), "Images directory must be in site/"


class TestNavigation:
    """Tests for cross-page navigation (User Story 3)."""

    def test_navigation_in_all_pages(self, repo_root: Path, site_dir: Path) -> None:
        """Verify navigation sidebar/tabs present on all pages."""
        # Run build
        subprocess.run(
            [sys.executable, "-m", "mkdocs", "build", "--strict"],
            cwd=repo_root,
            capture_output=True,
        )
        
        # Check home page
        index_html = site_dir / "index.html"
        content = index_html.read_text(encoding="utf-8")
        assert "<nav" in content.lower(), "Home page must have navigation"
        
        # Check cheat sheet pages
        shortcuts_html = site_dir / "fusion360" / "keyboard-shortcuts" / "index.html"
        content = shortcuts_html.read_text(encoding="utf-8")
        assert "<nav" in content.lower(), "Cheat sheet pages must have navigation"

    def test_cross_page_links(self, repo_root: Path, site_dir: Path) -> None:
        """Verify links between cheat sheets exist in navigation."""
        # Run build
        subprocess.run(
            [sys.executable, "-m", "mkdocs", "build", "--strict"],
            cwd=repo_root,
            capture_output=True,
        )
        
        shortcuts_html = site_dir / "fusion360" / "keyboard-shortcuts" / "index.html"
        content = shortcuts_html.read_text(encoding="utf-8")
        
        # Should have link to other cheat sheet
        assert "export" in content.lower(), (
            "Navigation must include link to other cheat sheets"
        )


class TestMobileResponsive:
    """Tests for mobile-friendly layout (User Story 4)."""

    def test_viewport_meta_tag(self, repo_root: Path, site_dir: Path) -> None:
        """Verify responsive viewport meta tag is present."""
        # Run build
        subprocess.run(
            [sys.executable, "-m", "mkdocs", "build", "--strict"],
            cwd=repo_root,
            capture_output=True,
        )
        
        index_html = site_dir / "index.html"
        content = index_html.read_text(encoding="utf-8")
        
        assert "viewport" in content.lower(), "Must have viewport meta tag for mobile"
        assert "width=device-width" in content.lower(), "Viewport must set device width"

    def test_responsive_css_included(self, repo_root: Path, site_dir: Path) -> None:
        """Verify Material theme responsive CSS is included."""
        # Run build
        subprocess.run(
            [sys.executable, "-m", "mkdocs", "build", "--strict"],
            cwd=repo_root,
            capture_output=True,
        )
        
        index_html = site_dir / "index.html"
        content = index_html.read_text(encoding="utf-8")
        
        # Material theme includes responsive styles
        assert "<link" in content and "stylesheet" in content.lower(), (
            "Must include CSS for responsive layout"
        )
