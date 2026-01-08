# Research: 3D Printing Cheat Sheet Website

**Feature**: 001-cheatsheet-site  
**Date**: 2026-01-07  
**Purpose**: Document technology choices, best practices, and design decisions

## Technology Selection

### Static Site Generator: MkDocs

**Decision**: Use MkDocs as the static site generator

**Rationale**: 
- Python-based (matches user's expertise)
- Purpose-built for documentation/reference sites (perfect fit for cheat sheets)
- Zero-configuration startup with sensible defaults
- Excellent markdown support with extensions
- Professional themes available (Material for MkDocs)
- Simple YAML configuration
- Fast build times for small sites
- Easy deployment to GitHub Pages, Netlify, Vercel

**Alternatives Considered**:
- **Astro**: Modern, performant, but requires Node.js/JavaScript ecosystem familiarity
- **Hugo**: Blazing fast, but Go templating has learning curve, not Python-based
- **Jekyll**: Ruby-based with complex dependencies, slower builds
- **Pelican**: Python-based but blog-focused rather than documentation-focused
- **Next.js**: React-based, significant overkill for static documentation site

**Best Practices**:
- Use Material for MkDocs theme for professional appearance and built-in features
- Enable search plugin for better UX (built-in to MkDocs)
- Use markdown extensions: tables, admonitions, code highlighting
- Organize content by tool/category in folder structure
- Use YAML frontmatter for metadata (title, description) when needed
- Keep images in organized subdirectories by cheat sheet

---

### Theme: Material for MkDocs

**Decision**: Use Material for MkDocs theme (mkdocs-material)

**Rationale**:
- Modern, professional design out-of-the-box
- Mobile-responsive by default (addresses US4 mobile requirements)
- WCAG 2.1 AA accessibility compliant (meets constitution principle III)
- Built-in navigation features (tabs, instant loading, search)
- Extensive customization options via YAML config
- Active maintenance and large community
- Excellent documentation

**Alternatives Considered**:
- **mkdocs default theme**: Functional but basic appearance
- **readthedocs theme**: Good but dated design
- **Custom theme**: Unnecessary complexity for this use case

**Best Practices**:
- Use built-in color palette options (primary/accent colors)
- Enable features: navigation tabs, instant loading, top navigation
- Configure social links if needed (GitHub repo)
- Use admonitions for callouts (tips, warnings, notes)
- Leverage built-in icons (Material Design icons)

---

### Markdown Extensions

**Decision**: Enable Python-Markdown extensions for enhanced formatting

**Rationale**:
- Tables: Essential for shortcuts reference (columns: shortcut, action, notes)
- Admonitions: Highlight tips, warnings, common pitfalls
- Code blocks: Show file paths, configuration snippets
- Definition lists: Good for glossary-style content
- Attribute lists: Add CSS classes to elements for custom styling

**Extensions to Enable**:
```yaml
markdown_extensions:
  - tables                    # Table support
  - admonition                # Callout boxes
  - pymdownx.details          # Collapsible sections
  - pymdownx.superfences      # Enhanced code blocks
  - pymdownx.tabbed           # Tabbed content (e.g., Windows/Mac shortcuts)
  - attr_list                 # Add attributes to elements
  - md_in_html                # Markdown in HTML blocks
```

---

### Content Organization

**Decision**: Organize content by tool with category folders

**Structure**:
```
docs/
├── index.md                      # Home/catalog page
├── fusion360/                    # F360 cheat sheets
│   ├── keyboard-shortcuts.md
│   └── export-to-bambu.md
├── bambu-studio/                 # Future Bambu cheat sheets
├── images/                       # Shared images
│   ├── fusion360/
│   └── bambu-studio/
```

**Rationale**:
- Clear hierarchy: tool → specific cheat sheets
- Scalable: easy to add new tools/cheat sheets
- Logical navigation: auto-generated sidebar groups by folder
- Asset organization: images near related content

**Best Practices**:
- Use lowercase, hyphenated filenames (URL-friendly)
- Keep markdown files focused (one topic per file)
- Use descriptive filenames that match page titles
- Place shared images in centralized location
- Use relative paths for images: `../images/fusion360/screenshot.png`

---

### Deployment Strategy

**Decision**: GitHub Pages or Netlify for static hosting

**Rationale**:
- Free hosting for public repositories
- Automatic deployment via GitHub Actions workflow
- Custom domain support
- HTTPS by default
- No server maintenance required
- Fast CDN delivery

**GitHub Actions Workflow**:
```yaml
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
          python-version: 3.11
      - run: pip install -r requirements.txt
      - run: mkdocs gh-deploy --force
```

**Alternative**: Netlify with similar automation via `netlify.toml` config

---

### Testing Approach

**Decision**: Minimal testing focused on build validation and content structure

**Test Types**:

1. **Contract Tests** (markdown structure validation):
   - Verify all markdown files have required frontmatter
   - Check image references are valid (files exist)
   - Validate internal links point to existing pages

2. **Integration Tests** (full site build):
   - Run `mkdocs build` successfully
   - Verify no broken links in generated HTML
   - Check that all expected pages are generated

3. **Manual/Visual Tests**:
   - Verify rendered output looks correct
   - Test navigation flows
   - Check mobile responsiveness
   - Validate accessibility (screen reader, keyboard nav)

**Rationale**: 
- Minimal custom code (mostly configuration and content)
- MkDocs itself is well-tested
- Content errors are obvious in rendered output
- Focus testing effort on structure validation vs. unit tests

**Best Practices**:
- Run `mkdocs build --strict` to fail on warnings
- Use link checker tools post-build
- Preview locally before committing: `mkdocs serve`
- Include build test in CI/CD pipeline

---

### Configuration Management

**Decision**: Single `mkdocs.yml` file for all configuration

**Key Configuration Sections**:
```yaml
site_name: kCheatSheet - 3D Printing References
site_description: Quick reference guides for Fusion 360, Bambu Studio, and 3D printing tools
site_url: https://yoursite.com

theme:
  name: material
  features:
    - navigation.instant    # Fast page loading
    - navigation.tabs       # Top-level tabs
    - navigation.sections   # Collapsible sidebar
    - search.highlight      # Highlight search terms
  palette:
    primary: indigo
    accent: blue

plugins:
  - search                  # Built-in search

nav:
  - Home: index.md
  - Fusion 360:
    - Keyboard Shortcuts: fusion360/keyboard-shortcuts.md
    - Export to Bambu: fusion360/export-to-bambu.md
```

**Best Practices**:
- Keep configuration minimal (use theme defaults)
- Document customizations with comments
- Use relative paths in `nav` section
- Test configuration changes with `mkdocs serve`

---

## Performance Considerations

### Build Performance
- **Expected**: <10 seconds for 10-20 pages
- **Optimization**: Minimal plugins, simple theme customization
- **Monitoring**: Track build time in CI/CD logs

### Runtime Performance
- **Static HTML**: Near-instant server response (<100ms)
- **Page Load**: <2s on standard broadband (per SC-002)
- **Asset Optimization**: 
  - Compress images (PNG → WebP if possible, keep <500KB)
  - Minify CSS/JS (handled by MkDocs build)
  - Use CDN for theme assets (Material theme default)

### Scalability
- **Current Scale**: 5-20 cheat sheets, <1000 daily visitors
- **Growth Path**: MkDocs handles 100s of pages efficiently
- **Limits**: If scale exceeds 1000+ pages, consider more powerful SSG (Hugo)

---

## Accessibility Requirements

**Target**: WCAG 2.1 Level AA (per constitution principle III)

**Material Theme Provides**:
- ✅ Keyboard navigation (tab order, focus indicators)
- ✅ Screen reader support (semantic HTML, ARIA labels)
- ✅ Color contrast compliance (theme color schemes tested)
- ✅ Responsive design (mobile, tablet, desktop)
- ✅ Skip to content link
- ✅ Accessible search functionality

**Content Author Responsibilities**:
- Provide alt text for images in markdown: `![Alt text](image.png)`
- Use proper heading hierarchy (H1 → H2 → H3, no skipping)
- Write descriptive link text (avoid "click here")
- Use tables with headers for tabular data
- Test with screen reader (NVDA, JAWS, VoiceOver)

---

## Security Considerations

**Static Site Benefits**:
- No server-side code execution (no injection vulnerabilities)
- No database (no SQL injection)
- No user authentication (no credential attacks)
- No form processing (no CSRF)

**Remaining Considerations**:
- Keep dependencies updated (MkDocs, theme, plugins)
- Use HTTPS for hosting (included with GitHub Pages/Netlify)
- No sensitive data in repository (all content is public)
- Configure CSP headers via hosting platform if needed

---

## Future Extensibility

**Potential Enhancements** (out of scope for v1):
- Search functionality (MkDocs includes this by default)
- Dark mode toggle (Material theme supports this)
- PDF export per cheat sheet
- Print-optimized styling
- Analytics integration (Google Analytics via plugin)
- Comments/feedback mechanism
- Multi-language support

**Migration Path**:
- Content is portable (standard markdown)
- Easy to switch SSG if needed (markdown is universal)
- Version control in Git enables rollback
- Static hosting is provider-agnostic

---

## Summary

All technology choices documented. No NEEDS CLARIFICATION items remain. Ready for Phase 1 (data model, contracts, quickstart).
