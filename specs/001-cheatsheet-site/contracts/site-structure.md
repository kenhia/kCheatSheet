# MkDocs Configuration Contract

**Feature**: 001-cheatsheet-site  
**Purpose**: Define the structure and configuration contract for the MkDocs site  
**Date**: 2026-01-07

## Configuration File: mkdocs.yml

This is the primary configuration contract for the MkDocs static site. All configuration is declarative in YAML format.

### Required Fields

```yaml
# Site Metadata (REQUIRED)
site_name: kCheatSheet - 3D Printing References
site_description: Quick reference guides for Fusion 360, Bambu Studio, and 3D printing tools
site_url: https://yoursite.com  # Update with actual domain

# Theme Configuration (REQUIRED)
theme:
  name: material
  
# Content Directory (IMPLICIT DEFAULT)
docs_dir: docs  # Default value, can be omitted
site_dir: site  # Default value, can be omitted
```

### Recommended Configuration

```yaml
site_name: kCheatSheet - 3D Printing References
site_description: Quick reference guides for Fusion 360, Bambu Studio, and 3D printing tools
site_author: Your Name
site_url: https://kcheatsheet.com

# Repository information (optional, enables "Edit on GitHub" links)
repo_url: https://github.com/kenhia/kCheatSheet
repo_name: GitHub
edit_uri: edit/main/docs/

theme:
  name: material
  
  # Color scheme
  palette:
    primary: indigo       # Primary color (navbar, links)
    accent: blue          # Accent color (hover effects)
  
  # Feature toggles
  features:
    - navigation.instant       # Instant page loading (SPA-like)
    - navigation.tracking      # URL updates on scroll
    - navigation.tabs          # Top-level navigation tabs
    - navigation.sections      # Group pages into sections
    - navigation.expand        # Expand sections by default
    - navigation.top           # Back-to-top button
    - search.highlight         # Highlight search terms
    - search.share             # Share search results link
    - content.code.copy        # Copy button on code blocks
  
  # Logo and favicon (optional)
  logo: images/logo.png        # If custom logo exists
  favicon: images/favicon.png  # If custom favicon exists

# Plugins
plugins:
  - search:                    # Built-in search (REQUIRED)
      separator: '[\s\-\.]+'   # Word separators for search indexing

# Markdown Extensions
markdown_extensions:
  - tables                     # Table support
  - admonition                 # Callout boxes (note, tip, warning)
  - pymdownx.details           # Collapsible admonitions
  - pymdownx.superfences       # Enhanced code blocks with syntax highlighting
  - pymdownx.tabbed:           # Tabbed content (e.g., Windows/Mac tabs)
      alternate_style: true
  - attr_list                  # Add CSS classes/attributes to elements
  - md_in_html                 # Markdown inside HTML blocks
  - pymdownx.emoji:            # Emoji support
      emoji_index: !!python/name:material.extensions.emoji.twemoji
      emoji_generator: !!python/name:material.extensions.emoji.to_svg

# Navigation Structure (optional, auto-generated if omitted)
nav:
  - Home: index.md
  - Fusion 360:
      - Keyboard Shortcuts: fusion360/keyboard-shortcuts.md
      - Export to Bambu Studio: fusion360/export-to-bambu.md
  # Add more categories and pages as they are created

# Extra Configuration (optional)
extra:
  # Social links in footer
  social:
    - icon: fontawesome/brands/github
      link: https://github.com/kenhia/kCheatSheet
  
  # Analytics (optional)
  # analytics:
  #   provider: google
  #   property: G-XXXXXXXXXX

# Copyright notice (optional)
copyright: Copyright &copy; 2026 Your Name
```

---

## Directory Structure Contract

### Required Directories

```
kCheatSheet/                    # Repository root
├── docs/                       # Content directory (REQUIRED)
│   └── index.md                # Home page (REQUIRED)
├── mkdocs.yml                  # Configuration (REQUIRED)
└── requirements.txt            # Python dependencies (REQUIRED for deployment)
```

### Recommended Directory Structure

```
kCheatSheet/
├── docs/                           # Content root
│   ├── index.md                    # Home page / catalog
│   ├── fusion360/                  # Category: Fusion 360
│   │   ├── keyboard-shortcuts.md   # Cheat sheet
│   │   └── export-to-bambu.md      # Cheat sheet
│   ├── bambu-studio/               # Category: Bambu Studio (future)
│   ├── images/                     # Static images
│   │   ├── fusion360/              # F360-specific images
│   │   └── shared/                 # Shared images
│   └── stylesheets/                # Custom CSS (optional)
│       └── extra.css               # Additional styles
│
├── tests/                          # Test suite
│   ├── test_site_structure.py      # Contract tests
│   └── test_build.py               # Integration tests
│
├── .github/                        # GitHub configuration
│   └── workflows/
│       └── deploy.yml              # CI/CD pipeline
│
├── mkdocs.yml                      # MkDocs configuration
├── requirements.txt                # mkdocs, mkdocs-material, plugins
├── .gitignore                      # Exclude site/ build directory
└── README.md                       # Repository documentation
```

---

## Content File Contract

### Markdown File Requirements

Every cheat sheet markdown file MUST:
1. Have a `.md` extension
2. Be located under `docs/` directory
3. Contain valid CommonMark/GFM markdown
4. Have at least one H1 heading OR frontmatter `title` field

### Frontmatter Schema (Optional)

```yaml
---
title: "Page Title"                 # Override H1 for title (optional)
description: "Brief description"    # For catalog and meta tags (optional)
---
```

### Image Reference Contract

Images MUST be referenced using one of these patterns:

**Relative path** (from current markdown file):
```markdown
![Alt text](../images/fusion360/screenshot.png)
```

**Absolute path** (from docs/ root):
```markdown
![Alt text](/images/fusion360/screenshot.png)
```

**Requirements**:
- All image paths MUST resolve to existing files
- Alt text MUST be provided (accessibility)
- Supported formats: PNG, JPG, JPEG, SVG, WebP, GIF

---

## Build Contract

### Build Commands

```bash
# Development server (live preview with auto-reload)
mkdocs serve
# Access at: http://localhost:8000

# Production build (generates site/ directory)
mkdocs build

# Production build with strict mode (fails on warnings)
mkdocs build --strict

# Deploy to GitHub Pages
mkdocs gh-deploy --force
```

### Build Output

```
site/                           # Generated static site (do not commit)
├── index.html                  # Home page
├── fusion360/
│   ├── keyboard-shortcuts/
│   │   └── index.html          # Cheat sheet page
│   └── export-to-bambu/
│       └── index.html          # Cheat sheet page
├── assets/                     # CSS, JS, fonts
├── images/                     # Copied static images
├── search/
│   └── search_index.json       # Search index
└── sitemap.xml                 # SEO sitemap
```

### Build Validation

The build MUST:
- Complete without errors in strict mode
- Generate HTML for every markdown file
- Copy all referenced images to `site/`
- Generate valid search index
- Create valid sitemap.xml

---

## Deployment Contract

### Requirements

1. **Python 3.8+** installed
2. **Dependencies** installed: `pip install -r requirements.txt`
3. **Configuration** valid: `mkdocs.yml` passes validation
4. **Content** present: At least `docs/index.md` exists

### Deployment Targets

**GitHub Pages** (recommended):
```yaml
# .github/workflows/deploy.yml
name: Deploy MkDocs
on:
  push:
    branches: [main]
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: mkdocs gh-deploy --force
```

**Netlify**:
```toml
# netlify.toml
[build]
  command = "pip install -r requirements.txt && mkdocs build"
  publish = "site"

[build.environment]
  PYTHON_VERSION = "3.11"
```

**Local Server**:
```bash
mkdocs build
cd site
python -m http.server 8000
```

---

## Dependencies Contract

### requirements.txt

```txt
# Core
mkdocs>=1.5.0,<2.0.0
mkdocs-material>=9.0.0,<10.0.0

# Markdown extensions (included in mkdocs-material)
pymdown-extensions>=10.0.0

# Optional plugins (uncomment if needed)
# mkdocs-awesome-pages-plugin  # Auto-generate navigation
# mkdocs-minify-plugin         # Minify HTML/CSS/JS
# mkdocs-redirects             # Handle URL redirects
```

### Version Constraints

- **Python**: 3.8+ (3.11 recommended for development)
- **MkDocs**: 1.5.x (stable, supports all features)
- **Material Theme**: 9.x (actively maintained, regular updates)

---

## Testing Contract

### Contract Tests

Validate that content follows structure requirements:

```python
# tests/test_site_structure.py

def test_all_markdown_files_have_title():
    """Every .md file must have H1 or frontmatter title"""
    
def test_all_images_exist():
    """All image references must resolve to existing files"""
    
def test_unique_page_titles():
    """No duplicate titles across all pages"""
    
def test_valid_frontmatter_yaml():
    """Frontmatter must parse as valid YAML"""
    
def test_no_broken_internal_links():
    """All internal markdown links must resolve"""
```

### Integration Tests

Validate that site builds correctly:

```python
# tests/test_build.py

def test_mkdocs_build_succeeds():
    """Site builds without errors"""
    result = subprocess.run(['mkdocs', 'build', '--strict'])
    assert result.returncode == 0

def test_all_pages_generated():
    """Expected HTML files exist in site/ directory"""
    assert os.path.exists('site/index.html')
    assert os.path.exists('site/fusion360/keyboard-shortcuts/index.html')
    
def test_search_index_generated():
    """Search functionality has valid index"""
    assert os.path.exists('site/search/search_index.json')
```

---

## Performance Contract

### Build Time

- **Target**: <10 seconds for sites with <50 pages
- **Measurement**: Time `mkdocs build` command
- **Optimization**: Minimize plugins, use built-in features

### Page Load Time

- **Target**: <2 seconds on standard broadband (per SC-002)
- **Factors**:
  - Static HTML (instant server response)
  - Material theme CSS/JS (cached)
  - Image optimization (<500KB per image)
  - CDN delivery (if using GitHub Pages/Netlify)

### Build Size

- **Expected**: <10MB for site with 20 pages and optimized images
- **Monitoring**: Track `site/` directory size after build

---

## Security Contract

### Content Security

- **No sensitive data** in markdown files (all content is public)
- **No credentials** in configuration files
- **No user input** processing (static site, read-only)

### Dependency Security

- **Pin versions** in requirements.txt
- **Update regularly**: `pip install --upgrade mkdocs mkdocs-material`
- **Monitor vulnerabilities**: Use Dependabot or similar tools

### Hosting Security

- **HTTPS required** (enforced by GitHub Pages/Netlify)
- **No server-side execution** (static HTML only)
- **CSP headers** (optional, via hosting platform)

---

## Maintenance Contract

### Content Updates

1. Add/edit markdown files in `docs/`
2. Commit changes to Git
3. Push to main branch
4. CI/CD automatically rebuilds and deploys

### Configuration Changes

1. Edit `mkdocs.yml`
2. Test locally: `mkdocs serve`
3. Validate build: `mkdocs build --strict`
4. Commit and push if successful

### Dependency Updates

```bash
# Check for updates
pip list --outdated

# Update dependencies
pip install --upgrade mkdocs mkdocs-material

# Update requirements.txt
pip freeze > requirements.txt

# Test build
mkdocs build --strict

# Commit if successful
```

---

## Summary

**Configuration**: Single `mkdocs.yml` file  
**Content**: Markdown files in `docs/` directory  
**Build**: `mkdocs build` generates `site/` directory  
**Deployment**: CI/CD pipeline auto-deploys on push to main  
**Testing**: Contract tests validate structure, integration tests validate build

All contracts documented. Ready for quickstart guide and task generation.
