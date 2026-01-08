---
description: "Task list for 3D Printing Cheat Sheet Website implementation"
---

# Tasks: 3D Printing Cheat Sheet Website

**Input**: Design documents from `/specs/001-cheatsheet-site/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md

**Tests**: Per constitution principle II (TDD), tests are MANDATORY. Tests MUST be written first, approved, and fail before implementation begins.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **MkDocs project**: `docs/` for content, `mkdocs.yml` for config, `tests/` for test suite
- All paths shown are from repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create MkDocs project structure (docs/, mkdocs.yml, requirements.txt, .gitignore)
- [ ] T002 Install Python dependencies (mkdocs>=1.5.0, mkdocs-material>=9.0.0) via requirements.txt
- [ ] T003 [P] Create mkdocs.yml with site metadata and Material theme configuration
- [ ] T004 [P] Create docs/index.md placeholder home page
- [ ] T005 [P] Create docs/images/ directory structure (fusion360/, shared/ subdirectories)
- [ ] T006 [P] Create tests/ directory with __init__.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T007 Configure markdown extensions in mkdocs.yml (tables, admonition, pymdownx.superfences, pymdownx.tabbed, attr_list, md_in_html)
- [ ] T008 [P] Configure Material theme features in mkdocs.yml (navigation.instant, navigation.tabs, navigation.sections, search.highlight, content.code.copy)
- [ ] T009 [P] Configure search plugin in mkdocs.yml
- [ ] T010 [P] Set up Python linting configuration (create pyproject.toml with ruff/pylint settings)
- [ ] T011 [P] Set up type checking configuration (create mypy.ini or pyproject.toml [tool.mypy])
- [ ] T012 Create pytest configuration in tests/conftest.py for contract and integration tests
- [ ] T013 Verify mkdocs build runs successfully with empty site (mkdocs build --strict)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Browse Cheat Sheet Catalog (Priority: P1) 🎯 MVP

**Goal**: Users can visit home page and see a catalog of available cheat sheets with titles and summaries

**Independent Test**: Navigate to home page, verify list of cheat sheets with titles and summaries appears

### Tests for User Story 1 (MANDATORY per Constitution II) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation (Red-Green-Refactor cycle)**

- [ ] T014 [P] [US1] Write contract test for home page structure in tests/test_site_structure.py (verify docs/index.md exists, has H1 heading)
- [ ] T015 [P] [US1] Write contract test for cheat sheet listing format in tests/test_site_structure.py (verify index.md links to cheat sheets with descriptions)
- [ ] T016 [P] [US1] Write integration test for home page build in tests/test_build.py (verify site/index.html generated correctly)
- [ ] T017 [P] [US1] Run tests to verify they FAIL (pytest tests/ -v)

### Implementation for User Story 1

- [ ] T018 [US1] Write docs/index.md with site title, description, and placeholder for cheat sheet links
- [ ] T019 [P] [US1] Create docs/fusion360/ directory for category
- [ ] T020 [P] [US1] Add navigation configuration to mkdocs.yml nav section with Home and Fusion 360 category
- [ ] T021 [US1] Update docs/index.md with manual links to initial cheat sheets (F360 keyboard shortcuts, F360 export workflow) with summaries
- [ ] T022 [US1] Build site locally (mkdocs serve) and verify home page displays catalog
- [ ] T023 [US1] Run tests to verify they PASS (pytest tests/test_site_structure.py tests/test_build.py -v)
- [ ] T024 [US1] Verify constitution compliance: Code formatted (ruff format .), linted (ruff check .), type checked (mypy .), unit tests pass

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently (home page with catalog works)

---

## Phase 4: User Story 2 - View Cheat Sheet Content (Priority: P1) 🎯 MVP

**Goal**: Users can click cheat sheet links and view rendered markdown content with images and proper formatting

**Independent Test**: Click a cheat sheet link from home page, verify markdown renders as HTML with images visible

### Tests for User Story 2 (MANDATORY per Constitution II) ⚠️

- [ ] T025 [P] [US2] Write contract test for markdown files in tests/test_site_structure.py (verify required frontmatter, H1 heading, valid markdown)
- [ ] T026 [P] [US2] Write contract test for image references in tests/test_site_structure.py (verify all image paths resolve to existing files)
- [ ] T027 [P] [US2] Write integration test for cheat sheet rendering in tests/test_build.py (verify HTML generated for each markdown file with proper formatting)
- [ ] T028 [P] [US2] Run tests to verify they FAIL (pytest tests/ -v)

### Implementation for User Story 2

- [ ] T029 [P] [US2] Create docs/fusion360/keyboard-shortcuts.md with frontmatter (title, description) and content (navigation shortcuts, modeling shortcuts, tips sections with tables)
- [ ] T030 [P] [US2] Create docs/fusion360/export-to-bambu.md with frontmatter and content (multi-step workflow with prerequisites, steps 1-6, troubleshooting, best practices)
- [ ] T031 [P] [US2] Add sample images to docs/images/fusion360/ directory (screenshots for keyboard shortcuts, export dialog images for workflow)
- [ ] T032 [P] [US2] Reference images in keyboard-shortcuts.md using markdown image syntax with relative paths
- [ ] T033 [P] [US2] Reference images in export-to-bambu.md with step-by-step screenshots
- [ ] T034 [US2] Update mkdocs.yml nav section to include both cheat sheets under Fusion 360 category
- [ ] T035 [US2] Build site and verify markdown renders correctly (mkdocs serve, check formatting, images, tables, admonitions)
- [ ] T036 [US2] Run tests to verify they PASS (pytest tests/ -v)
- [ ] T037 [US2] Verify constitution compliance: Code formatted, linted, type checked, tests pass

**Checkpoint**: At this point, User Stories 1 AND 2 are both complete (browse catalog + view rendered content)

---

## Phase 5: User Story 3 - Navigate Between Cheat Sheets (Priority: P2)

**Goal**: Users can navigate between cheat sheets without returning to home page via persistent navigation menu

**Independent Test**: View one cheat sheet, click navigation link to view another directly

### Tests for User Story 3 (MANDATORY per Constitution II) ⚠️

- [ ] T038 [P] [US3] Write integration test for navigation presence in tests/test_build.py (verify sidebar/tabs exist on all pages)
- [ ] T039 [P] [US3] Write integration test for cross-page navigation in tests/test_build.py (verify links between cheat sheets work)
- [ ] T040 [P] [US3] Run tests to verify they FAIL (pytest tests/ -v)

### Implementation for User Story 3

- [ ] T041 [US3] Enable navigation.tabs feature in mkdocs.yml theme features (displays top-level categories as tabs)
- [ ] T042 [US3] Enable navigation.sections feature in mkdocs.yml (displays sidebar with expandable sections)
- [ ] T043 [US3] Verify navigation menu automatically includes all cheat sheets from mkdocs.yml nav configuration
- [ ] T044 [US3] Build site and verify navigation appears on all pages with links to all cheat sheets (mkdocs serve)
- [ ] T045 [US3] Test cross-navigation: from keyboard-shortcuts.md navigate to export-to-bambu.md using sidebar/tabs
- [ ] T046 [US3] Run tests to verify they PASS (pytest tests/ -v)
- [ ] T047 [US3] Verify constitution compliance: Code formatted, linted, type checked, tests pass

**Checkpoint**: At this point, User Stories 1, 2, AND 3 are complete (browse + view + navigate)

---

## Phase 6: User Story 4 - Mobile-Friendly Viewing (Priority: P3)

**Goal**: Content is readable and navigable on mobile devices without horizontal scrolling

**Independent Test**: Access site on mobile device, verify content scales properly and navigation is touch-accessible

### Tests for User Story 4 (MANDATORY per Constitution II) ⚠️

- [ ] T048 [P] [US4] Write contract test for responsive meta tags in tests/test_build.py (verify viewport meta tag present in generated HTML)
- [ ] T049 [P] [US4] Write integration test for mobile layout in tests/test_build.py (verify Material theme responsive CSS included)
- [ ] T050 [P] [US4] Run tests to verify they FAIL (pytest tests/ -v)

### Implementation for User Story 4

- [ ] T051 [US4] Verify Material theme responsive configuration in mkdocs.yml (Material theme is responsive by default)
- [ ] T052 [US4] Test mobile navigation: verify hamburger menu appears on small screens (mkdocs serve, resize browser to mobile width)
- [ ] T053 [US4] Test mobile content: verify text wraps, images scale down, tables scroll horizontally if needed
- [ ] T054 [US4] Test mobile touch targets: verify navigation links are easily tappable (Material theme provides this)
- [ ] T055 [US4] Optimize images for mobile: verify all images in docs/images/ are <500KB (compress if needed)
- [ ] T056 [US4] Run tests to verify they PASS (pytest tests/ -v)
- [ ] T057 [US4] Verify constitution compliance: Code formatted, linted, type checked, tests pass

**Checkpoint**: At this point, all 4 User Stories are complete (browse + view + navigate + mobile)

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Finalize deployment, documentation, and accessibility

- [ ] T058 [P] Create .github/workflows/deploy.yml for GitHub Actions deployment (build and deploy on push to main)
- [ ] T059 [P] Configure GitHub Pages in repository settings (branch: gh-pages)
- [ ] T060 [P] Create docs/stylesheets/extra.css for any custom styling (optional, Material theme provides good defaults)
- [ ] T061 [P] Add social links to mkdocs.yml extra section (GitHub repository link)
- [ ] T062 [P] Add copyright notice to mkdocs.yml
- [ ] T063 Create README.md in repository root with project overview, setup instructions, contribution guidelines
- [ ] T064 [P] Verify all images have descriptive alt text in markdown files (accessibility requirement)
- [ ] T065 [P] Verify proper heading hierarchy in all markdown files (H1 → H2 → H3, no skipping levels)
- [ ] T066 Run full site build with strict mode (mkdocs build --strict) to catch warnings
- [ ] T067 Run all tests to verify complete site (pytest tests/ -v --cov)
- [ ] T068 Manual accessibility check: test with screen reader (NVDA/JAWS/VoiceOver), verify keyboard navigation works
- [ ] T069 Manual performance check: verify page load times <2s on standard broadband (test with throttling)
- [ ] T070 Push to main branch and verify GitHub Actions deployment succeeds
- [ ] T071 Final verification: visit deployed site, test all user stories end-to-end

**Final Checkpoint**: All user stories work, site is deployed, constitution compliance verified

---

## Implementation Strategy

### MVP Scope (Recommended First Delivery)

**Include**:
- Phase 1: Setup ✅
- Phase 2: Foundational ✅
- Phase 3: User Story 1 (Browse Catalog) ✅
- Phase 4: User Story 2 (View Content) ✅

**Result**: Working static site with home page catalog and two cheat sheets viewable

**Why**: This delivers immediate value (users can browse and view cheat sheets) and validates core functionality

### Incremental Delivery After MVP

- **Sprint 2**: Phase 5 (User Story 3 - Navigation) - Enhances UX but site is functional without it
- **Sprint 3**: Phase 6 (User Story 4 - Mobile) - Adds mobile support for workshop use
- **Sprint 4**: Phase 7 (Polish) - Deployment automation and final touches

---

## Dependencies & Execution Order

### Story Completion Dependencies

```mermaid
graph TD
    Setup[Phase 1: Setup] --> Foundational[Phase 2: Foundational]
    Foundational --> US1[Phase 3: US1 Browse]
    Foundational --> US2[Phase 4: US2 View]
    US1 --> US3[Phase 5: US3 Navigate]
    US2 --> US3
    US3 --> US4[Phase 6: US4 Mobile]
    US4 --> Polish[Phase 7: Polish]
```

**Critical Path**: Setup → Foundational → (US1 + US2) → US3 → US4 → Polish

**Blocking Relationships**:
- Phase 2 (Foundational) MUST complete before any user story work begins
- US1 and US2 (both P1) can run in parallel after Foundational
- US3 (P2) requires US1 and US2 to be complete (needs content to navigate)
- US4 (P3) can start after US3 (tests mobile view of existing navigation)
- Polish requires all user stories complete

### Parallel Execution Opportunities

**During Foundational Phase (Phase 2)**:
```bash
# These tasks have no dependencies on each other
T008 & T009 & T010 & T011  # Config tasks
```

**During US1 Implementation**:
```bash
# These tasks can run in parallel
T014 & T015 & T016  # Test writing
T019 & T020          # Directory and nav setup
```

**During US2 Implementation**:
```bash
# These tasks can run in parallel
T025 & T026 & T027  # Test writing
T029 & T030          # Cheat sheet content creation
T031 & T032 & T033  # Image handling
```

**During Polish Phase**:
```bash
# These tasks are independent
T058 & T059 & T060 & T061 & T062 & T063 & T064 & T065  # All can run in parallel
```

**Maximum Parallelism**: Up to 8 tasks can run simultaneously during Polish phase

---

## Task Summary

**Total Tasks**: 71
- **Phase 1 (Setup)**: 6 tasks
- **Phase 2 (Foundational)**: 7 tasks
- **Phase 3 (US1 - P1)**: 11 tasks (4 tests + 7 implementation)
- **Phase 4 (US2 - P1)**: 13 tasks (4 tests + 9 implementation)
- **Phase 5 (US3 - P2)**: 10 tasks (3 tests + 7 implementation)
- **Phase 6 (US4 - P3)**: 10 tasks (3 tests + 7 implementation)
- **Phase 7 (Polish)**: 14 tasks

**Parallelizable Tasks**: 42 tasks marked with [P] (59% can run in parallel)

**Story Distribution**:
- Setup/Foundational: 13 tasks (infrastructure)
- User Story 1: 11 tasks (browse catalog)
- User Story 2: 13 tasks (view content)
- User Story 3: 10 tasks (navigation)
- User Story 4: 10 tasks (mobile)
- Polish: 14 tasks (deployment and final touches)

**Test Coverage**: 14 test tasks (20% of total), distributed across all user stories per TDD requirement

---

## Validation Checklist

✅ **Format Compliance**:
- All tasks follow `- [ ] [TaskID] [P?] [Story?] Description with file path` format
- Sequential Task IDs (T001-T071)
- [P] markers on parallelizable tasks
- [US1], [US2], [US3], [US4] story labels on user story tasks
- Exact file paths included in task descriptions

✅ **Organization**:
- Tasks grouped by phase (Setup → Foundational → User Stories → Polish)
- User stories in priority order (P1, P1, P2, P3)
- Tests before implementation per TDD (Red-Green-Refactor)
- Clear checkpoints after each phase

✅ **Constitution Compliance**:
- TDD enforced: Tests mandatory, written first, must fail then pass
- 80%+ coverage target achievable (14 test tasks for 71 total)
- Code quality: Linting, type checking, formatting tasks included
- Performance: Build time and page load verification tasks included

✅ **Independent Testing**:
- Each user story has independent test criteria
- Checkpoints after each phase verify story completeness
- MVP scope (US1 + US2) delivers standalone value

**Ready for Implementation**: All tasks are actionable, specific, and independently executable.
