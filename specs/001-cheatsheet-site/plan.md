# Implementation Plan: 3D Printing Cheat Sheet Website

**Branch**: `001-cheatsheet-site` | **Date**: 2026-01-07 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-cheatsheet-site/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Build a static website for hosting 3D printing reference materials (cheat sheets) using MkDocs. The site will render markdown files to HTML, display images, and provide navigation between cheat sheets. Users can browse a catalog on the home page and view individual cheat sheets. Content is managed through repository files (no database or user authentication). Initial content includes two cheat sheets: F360-to-Bambu-Studio export workflow and Fusion 360 keyboard shortcuts.

## Technical Context

**Language/Version**: Python 3.11+ (MkDocs requires Python 3.8+, using latest stable)  
**Primary Dependencies**: MkDocs 1.5+, mkdocs-material theme (optional but recommended), Python-Markdown extensions  
**Storage**: Markdown files in repository, images as static assets (no database)  
**Testing**: pytest for any custom plugins/scripts, manual/visual testing for rendered output  
**Target Platform**: Static HTML/CSS/JS deployable to any web server (GitHub Pages, Netlify, Vercel, local server)
**Project Type**: Single (documentation site generator)  
**Performance Goals**: Page load <2s on standard broadband, build time <10s for initial content (<20 pages)  
**Constraints**: Static site only (no server-side rendering or dynamic backend), browser compatibility (modern browsers only)  
**Scale/Scope**: Small reference site (~5-20 cheat sheets initially), minimal traffic (<1000 daily visitors expected)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

This feature MUST comply with all core principles:

- [x] **Code Quality Standards (I)**: Modular design planned (MkDocs plugins architecture), code review workflow via GitHub PRs, Python linting (ruff/pylint) and type checking (mypy) configured in development workflow
- [x] **Test-Driven Development (II)**: TDD approach confirmed for custom scripts/plugins, test types: unit tests (pytest for Python utilities), integration tests (full site build verification), contract tests (markdown structure validation); 80%+ coverage target for custom code (MkDocs core is pre-tested)
- [x] **User Experience Consistency (III)**: Material for MkDocs theme provides design system, accessibility built-in (WCAG 2.1 AA compliant theme), navigation patterns consistent (automatic sidebar generation), error handling via custom 404 page
- [x] **Performance Requirements (IV)**: Response time targets met by static hosting (<100ms server response, <2s page load per spec SC-002), resource budgets: minimal (static HTML/CSS/JS only), no monitoring needed for static site (hosting platform provides basic metrics)

Any principle violations MUST be justified in "Complexity Tracking" section below.

## Project Structure

### Documentation (this feature)

```text
specs/001-cheatsheet-site/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
│   └── site-structure.yml  # MkDocs configuration contract
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)

```text
# MkDocs project structure (single project)
docs/
├── index.md                    # Home page with cheat sheet catalog
├── fusion360/
│   ├── keyboard-shortcuts.md   # Cheat sheet: F360 shortcuts
│   └── export-to-bambu.md      # Cheat sheet: F360 → Bambu workflow
├── images/                     # Shared images for all cheat sheets
│   └── (screenshots, diagrams)
└── stylesheets/                # Custom CSS if needed
    └── extra.css

mkdocs.yml                      # MkDocs configuration
requirements.txt                # Python dependencies (mkdocs, plugins)
.github/
└── workflows/
    └── deploy.yml              # CI/CD for auto-deployment

tests/                          # Test suite for custom code
├── test_site_structure.py      # Verify markdown files are valid
└── test_build.py               # Integration test: full site builds
```

**Structure Decision**: Using standard MkDocs single-project structure. The `docs/` directory contains all markdown content organized by tool/category. MkDocs automatically generates navigation from the folder structure, with customization in `mkdocs.yml`. No backend code needed—only configuration and content files.

## Complexity Tracking

> **No violations - all constitution principles satisfied**

This feature complies with all constitution principles without exceptions. The static site approach with MkDocs minimizes complexity while meeting all requirements.
