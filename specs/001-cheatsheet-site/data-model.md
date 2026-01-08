# Data Model: 3D Printing Cheat Sheet Website

**Feature**: 001-cheatsheet-site  
**Date**: 2026-01-07  
**Purpose**: Define data entities and their relationships

## Overview

This is a static content site with no runtime database. All "data" is represented as markdown files with optional frontmatter metadata. MkDocs reads these files at build time and generates static HTML.

## Entities

### CheatSheet

**Purpose**: A reference document for a specific tool, process, or technique related to 3D printing.

**Representation**: Markdown file in `docs/` directory

**Attributes**:
- **filepath** (string, required): Relative path from `docs/`, e.g., `fusion360/keyboard-shortcuts.md`
- **title** (string, required): Display title for the cheat sheet
  - Source: Markdown H1 header or YAML frontmatter `title`
  - Example: "Fusion 360 Keyboard Shortcuts"
- **summary** (string, optional): Brief description shown in catalog
  - Source: YAML frontmatter `description` field
  - Length: 1-2 sentences, ~100-150 characters
  - Example: "Essential keyboard shortcuts for Fusion 360 to speed up your 3D modeling workflow"
- **category** (string, implied): Tool or topic area
  - Source: Parent directory name
  - Examples: "fusion360", "bambu-studio", "general"
- **content** (markdown, required): Full cheat sheet content
  - Source: Markdown body (everything after frontmatter)
  - Supports: headings, lists, tables, images, code blocks, admonitions
- **images** (array of strings, optional): Referenced image files
  - Source: Markdown image syntax `![alt](path)`
  - Paths: Relative to markdown file or absolute from `docs/`
  - Example: `../images/fusion360/export-dialog.png`
- **last_updated** (datetime, optional): Last modification timestamp
  - Source: Git commit date or YAML frontmatter
  - Used for: "Last updated" footer in rendered page

**Validation Rules**:
- Title MUST be unique across all cheat sheets
- Filepath MUST end with `.md` extension
- Summary SHOULD be present for catalog display (fallback to first paragraph)
- All image paths MUST resolve to existing files
- Content MUST be valid CommonMark/GFM markdown

**Example Structure**:
```markdown
---
title: Fusion 360 Keyboard Shortcuts
description: Essential keyboard shortcuts for Fusion 360 to speed up your 3D modeling workflow
---

# Fusion 360 Keyboard Shortcuts

Quick reference for the most commonly used shortcuts...

## Navigation
...
```

---

### Category

**Purpose**: Logical grouping of related cheat sheets by tool or topic.

**Representation**: Directory under `docs/`

**Attributes**:
- **name** (string, required): Directory name (lowercase, hyphenated)
  - Example: "fusion360", "bambu-studio", "printing-tips"
- **display_name** (string, optional): Human-readable name for navigation
  - Source: YAML frontmatter in category index file OR directory name (titlecased)
  - Example: "Fusion 360" (from "fusion360" directory)
- **description** (string, optional): Category overview
  - Source: YAML frontmatter in category `index.md` file
  - Example: "Reference materials for Autodesk Fusion 360 CAD software"
- **cheat_sheets** (array of CheatSheet, computed): All cheat sheets in this category
  - Source: All `.md` files in the category directory (excluding `index.md`)
  - Sorted: Alphabetically by title

**Validation Rules**:
- Name MUST be URL-safe (lowercase, alphanumeric, hyphens only)
- Name MUST be unique across all categories
- Directory MUST contain at least one cheat sheet markdown file

**Example Structure**:
```
docs/fusion360/
├── index.md                     # Category landing page (optional)
├── keyboard-shortcuts.md        # CheatSheet
└── export-to-bambu.md           # CheatSheet
```

---

### HomePage (Catalog)

**Purpose**: Landing page that lists all available cheat sheets with summaries.

**Representation**: `docs/index.md` markdown file

**Attributes**:
- **site_title** (string, required): Main heading
  - Source: `site_name` in `mkdocs.yml`
  - Example: "kCheatSheet - 3D Printing References"
- **site_description** (string, optional): Subtitle or intro paragraph
  - Source: `site_description` in `mkdocs.yml` or index.md content
  - Example: "Quick reference guides for Fusion 360, Bambu Studio, and 3D printing tools"
- **cheat_sheets** (array of CheatSheet, computed): All cheat sheets across all categories
  - Source: All `.md` files in `docs/` (recursively, excluding index files)
  - Displayed: Title, summary, link
  - Grouping: By category (optional, based on theme)

**Rendering Logic**:
- MkDocs automatically builds navigation from folder structure
- Material theme can display cards or list format
- Custom index.md can manually list cheat sheets with links
- Automatic approach: Use `awesome-pages` plugin to auto-generate

**Example Content**:
```markdown
# kCheatSheet

Welcome to kCheatSheet, your quick reference for 3D printing tools and workflows.

## Available Cheat Sheets

### Fusion 360
- [Keyboard Shortcuts](fusion360/keyboard-shortcuts.md) - Essential keyboard shortcuts to speed up your workflow
- [Export to Bambu Studio](fusion360/export-to-bambu.md) - Step-by-step guide for exporting STL files

### Coming Soon
More cheat sheets for Bambu Studio, PrusaSlicer, and general 3D printing tips!
```

---

### Image Asset

**Purpose**: Visual aids embedded in cheat sheets (screenshots, diagrams, icons).

**Representation**: Image files in `docs/images/` directory

**Attributes**:
- **filepath** (string, required): Relative path from `docs/`
  - Example: `images/fusion360/export-dialog.png`
- **alt_text** (string, required): Accessibility description
  - Source: Markdown image alt text
  - Example: `![Export dialog showing STL options](path/to/image.png)`
- **format** (string, inferred): Image file type
  - Supported: PNG, JPG/JPEG, SVG, WebP, GIF
  - Preferred: PNG for screenshots, SVG for diagrams
- **size** (bytes, inferred): File size
  - Target: <500KB per image (constitution performance requirements)

**Validation Rules**:
- All images referenced in markdown MUST exist at specified path
- Format MUST be supported by web browsers
- Alt text MUST be provided (accessibility requirement)
- File size SHOULD be optimized (compress before committing)

**Best Practices**:
- Organize by category: `images/fusion360/`, `images/bambu-studio/`
- Use descriptive filenames: `export-dialog-stl-options.png` not `img1.png`
- Compress images before committing (use tools like ImageOptim, TinyPNG)
- Consider WebP format for better compression

---

## Relationships

```
HomePage (index.md)
  └─ lists ──> CheatSheet[] (all cheat sheets)
                  │
                  └─ grouped by ──> Category (directory)
                                      │
                                      └─ contains ──> CheatSheet[] (in that dir)
                                                          │
                                                          └─ references ──> Image[] (inline images)

Navigation (mkdocs.yml or auto-generated)
  └─ structures ──> Category[]
                      └─ contains ──> CheatSheet[]
```

**Key Points**:
- One-to-many: Category → CheatSheets
- One-to-many: CheatSheet → Images
- No runtime database: all relationships computed at build time
- No circular dependencies: linear content hierarchy

---

## State Transitions

Since this is a static site, there are no runtime state changes. All states occur during **build time**:

1. **Source State** (in repository):
   - Markdown files in `docs/`
   - Images in `docs/images/`
   - Configuration in `mkdocs.yml`

2. **Build State** (mkdocs build):
   - Parse markdown files
   - Extract metadata (frontmatter)
   - Convert markdown to HTML
   - Copy static assets
   - Generate navigation structure
   - Apply theme templates

3. **Deployed State** (static hosting):
   - HTML files in `site/` directory
   - CSS, JS, images copied to `site/`
   - Ready to serve over HTTP

**No user-triggered state changes**: Users only read content (FR-007, FR-008).

---

## Validation & Integrity

### At Build Time

MkDocs provides validation:
- **Strict Mode**: `mkdocs build --strict` fails on warnings
- **Link Checking**: Detects broken internal links
- **Markdown Parsing**: Reports syntax errors

### Additional Validation (Custom Tests)

**Contract Tests** (`tests/test_site_structure.py`):
```python
def test_all_cheat_sheets_have_title():
    """Every markdown file must have an H1 heading or frontmatter title"""
    
def test_all_images_exist():
    """All image references must point to existing files"""
    
def test_unique_cheat_sheet_titles():
    """No duplicate titles across all cheat sheets"""
    
def test_valid_frontmatter():
    """Frontmatter must be valid YAML if present"""
```

**Integration Tests** (`tests/test_build.py`):
```python
def test_site_builds_successfully():
    """Full site build completes without errors"""
    
def test_all_pages_generated():
    """Expected HTML files exist in site/ output"""
```

---

## Content Schema (Frontmatter)

**Optional YAML frontmatter** for CheatSheet markdown files:

```yaml
---
# Optional but recommended
title: "Fusion 360 Keyboard Shortcuts"          # Override H1 for page title
description: "Essential shortcuts for F360"     # Shown in catalog & meta tags
tags: ["fusion360", "shortcuts", "modeling"]    # For future search/filtering
author: "Your Name"                             # Attribution (optional)
date: 2026-01-07                                # Creation date (optional)
last_updated: 2026-01-07                        # Update tracking (optional)
difficulty: "beginner"                          # Skill level indicator (optional)
---
```

**All fields are optional**. MkDocs has sensible fallbacks:
- `title`: Falls back to first H1 heading
- `description`: Falls back to first paragraph (for meta tags)
- Tags, author, dates: Not displayed by default theme (custom needed)

---

## Summary

**Core Entity**: CheatSheet (markdown file)  
**Grouping**: Category (directory)  
**Presentation**: HomePage (index.md), Navigation (auto-generated)  
**Assets**: Images (static files)

**No runtime database needed**. All relationships established at build time from filesystem structure.

**Simplicity**: This model aligns with constitution principle (simplicity) and FR-011 (static content).
