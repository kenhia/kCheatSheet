"""Contract tests for site structure validation."""

from pathlib import Path

import yaml


class TestHomePageStructure:
    """Tests for home page (docs/index.md) structure."""

    def test_home_page_exists(self, docs_dir: Path) -> None:
        """Verify docs/index.md exists."""
        home_page = docs_dir / "index.md"
        assert home_page.exists(), "docs/index.md must exist"
        assert home_page.is_file(), "docs/index.md must be a file"

    def test_home_page_has_h1_heading(self, docs_dir: Path) -> None:
        """Verify docs/index.md contains an H1 heading."""
        home_page = docs_dir / "index.md"
        content = home_page.read_text(encoding="utf-8")

        # Check for H1 heading (starts with single #)
        lines = content.splitlines()
        h1_found = any(line.startswith("# ") for line in lines)

        assert h1_found, "docs/index.md must contain at least one H1 heading (# Title)"

    def test_home_page_not_empty(self, docs_dir: Path) -> None:
        """Verify docs/index.md is not empty."""
        home_page = docs_dir / "index.md"
        content = home_page.read_text(encoding="utf-8")

        assert len(content.strip()) > 0, "docs/index.md must not be empty"


class TestCheatSheetListingFormat:
    """Tests for cheat sheet listing format on home page."""

    def test_home_page_has_links_section(self, docs_dir: Path) -> None:
        """Verify home page contains a section for cheat sheet links."""
        home_page = docs_dir / "index.md"
        content = home_page.read_text(encoding="utf-8")

        # Look for section headers that might contain cheat sheet links
        # This will initially fail until we add the actual cheat sheet links
        has_cheatsheet_section = (
            "cheat sheet" in content.lower()
            or "available" in content.lower()
            or "catalog" in content.lower()
        )

        assert has_cheatsheet_section, (
            "Home page must contain a section describing available cheat sheets"
        )

    def test_home_page_has_markdown_links(self, docs_dir: Path) -> None:
        """Verify home page contains markdown links to cheat sheets."""
        home_page = docs_dir / "index.md"
        content = home_page.read_text(encoding="utf-8")

        # Look for markdown link syntax: [text](path.md)
        # This test will fail initially until we add actual cheat sheet links
        import re

        md_links = re.findall(r"\[([^\]]+)\]\(([^)]+\.md)\)", content)

        # We expect at least 2 links (for the 2 initial cheat sheets)
        assert len(md_links) >= 2, (
            f"Home page must contain at least 2 markdown links to cheat sheets, "
            f"found {len(md_links)}"
        )

    def test_cheat_sheet_links_have_descriptions(self, docs_dir: Path) -> None:
        """Verify each cheat sheet link has an accompanying description."""
        home_page = docs_dir / "index.md"
        content = home_page.read_text(encoding="utf-8")

        import re

        # Find all markdown links
        md_links = re.findall(r"\[([^\]]+)\]\(([^)]+\.md)\)", content)

        # For each link, verify there's descriptive text nearby
        # This is a simple check - in practice, descriptions should be on the same line or nearby
        for link_text, _link_path in md_links:
            # Check if link_text is descriptive (more than just a filename)
            assert len(link_text) > 5, f"Link '{link_text}' should have a descriptive title"


class TestMarkdownFileContracts:
    """Tests for individual cheat sheet markdown files."""

    def test_all_fusion360_cheat_sheets_exist(self, docs_dir: Path) -> None:
        """Verify expected Fusion 360 cheat sheet files exist."""
        fusion360_dir = docs_dir / "fusion360"

        # Expected files based on spec
        expected_files = [
            "keyboard-shortcuts.md",
            "export-to-bambu.md",
        ]

        for filename in expected_files:
            filepath = fusion360_dir / filename
            assert filepath.exists(), f"{filename} must exist in fusion360/ directory"

    def test_cheat_sheets_have_frontmatter(self, docs_dir: Path) -> None:
        """Verify cheat sheet markdown files have YAML frontmatter."""
        fusion360_dir = docs_dir / "fusion360"

        for md_file in fusion360_dir.glob("*.md"):
            content = md_file.read_text(encoding="utf-8")

            # Check for frontmatter delimiters
            assert content.startswith("---"), f"{md_file.name} must start with frontmatter (---)"

            # Extract frontmatter
            lines = content.split("\n")
            frontmatter_end = None
            for i, line in enumerate(lines[1:], start=1):
                if line.strip() == "---":
                    frontmatter_end = i
                    break

            assert frontmatter_end is not None, f"{md_file.name} frontmatter must end with ---"

            # Parse YAML
            frontmatter_text = "\n".join(lines[1:frontmatter_end])
            frontmatter = yaml.safe_load(frontmatter_text)

            # Verify required fields
            assert "title" in frontmatter, f"{md_file.name} must have 'title' in frontmatter"
            assert "description" in frontmatter, (
                f"{md_file.name} must have 'description' in frontmatter"
            )

    def test_cheat_sheets_have_h1_heading(self, docs_dir: Path) -> None:
        """Verify cheat sheet files have H1 headings."""
        fusion360_dir = docs_dir / "fusion360"

        for md_file in fusion360_dir.glob("*.md"):
            content = md_file.read_text(encoding="utf-8")

            # Skip frontmatter
            if content.startswith("---"):
                parts = content.split("---", 2)
                if len(parts) >= 3:
                    content = parts[2]

            lines = content.splitlines()
            h1_found = any(line.startswith("# ") for line in lines)

            assert h1_found, f"{md_file.name} must contain at least one H1 heading"

    def test_cheat_sheets_valid_markdown(self, docs_dir: Path) -> None:
        """Verify cheat sheet files are valid markdown."""
        fusion360_dir = docs_dir / "fusion360"

        for md_file in fusion360_dir.glob("*.md"):
            content = md_file.read_text(encoding="utf-8")

            # Basic validation - file should not be empty
            assert len(content.strip()) > 0, f"{md_file.name} must not be empty"

            # Should have some content after frontmatter
            if content.startswith("---"):
                parts = content.split("---", 2)
                if len(parts) >= 3:
                    body_content = parts[2].strip()
                    assert len(body_content) > 50, (
                        f"{md_file.name} must have substantive content (>50 chars)"
                    )


class TestImageReferences:
    """Tests for image reference validation."""

    def test_all_image_paths_resolve(self, docs_dir: Path) -> None:
        """Verify all image references in markdown point to existing files."""
        import re

        # Scan all markdown files
        for md_file in docs_dir.rglob("*.md"):
            content = md_file.read_text(encoding="utf-8")

            # Find markdown image syntax: ![alt](path)
            images = re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", content)

            for _alt_text, img_path in images:
                # Resolve relative paths
                if img_path.startswith("/"):
                    # Absolute from docs/ root
                    resolved_path = docs_dir / img_path.lstrip("/")
                elif img_path.startswith("http"):
                    # External URL - skip validation
                    continue
                else:
                    # Relative to markdown file
                    resolved_path = (md_file.parent / img_path).resolve()

                assert resolved_path.exists(), (
                    f"Image reference in {md_file.name} points to non-existent file: {img_path}"
                )

    def test_images_have_alt_text(self, docs_dir: Path) -> None:
        """Verify all images have descriptive alt text."""
        import re

        for md_file in docs_dir.rglob("*.md"):
            content = md_file.read_text(encoding="utf-8")

            # Find markdown image syntax
            images = re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", content)

            for alt_text, img_path in images:
                assert len(alt_text.strip()) > 0, (
                    f"Image in {md_file.name} ({img_path}) must have alt text for accessibility"
                )
