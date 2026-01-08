<!--
  ============================================================================
  SYNC IMPACT REPORT
  ============================================================================
  Version Change: 1.0.0 → 1.1.0
  
  Modified Principles: None
  
  Modified Sections:
  - Development Standards: Added "Phase Workflow" subsection with 3 new requirements:
    * Phase completion alignment check (verification step)
    * Pre-phase commit encouragement (workflow guidance)
    * Pre-commit validation gates (MANDATORY: formatting, linting, unit tests)
  
  Added Sections: None
  
  Removed Sections: None
  
  Templates Status:
  ✅ plan-template.md - No changes needed (phase workflow applies to all features)
  ✅ spec-template.md - No changes needed (alignment checks reference spec)
  ✅ tasks-template.md - No changes needed (phase checkpoints already exist)
  
  Follow-up TODOs: None
  
  Amendment Rationale: Added explicit phase workflow requirements to improve code
  quality control and version control hygiene throughout development lifecycle.
  ============================================================================
-->

# kCheatSheet Constitution

## Core Principles

### I. Code Quality Standards

Every contribution to kCheatSheet MUST maintain high code quality through:
- **Clear and Readable Code**: Code MUST be self-documenting with meaningful names, appropriate comments for complex logic, and adherence to language-specific style guides
- **Modular Design**: Code MUST be organized into single-responsibility modules with clear interfaces and minimal coupling
- **Code Review**: All changes MUST undergo peer review before merge; reviewers MUST verify adherence to quality standards
- **Static Analysis**: Code MUST pass linting and type checking without warnings; suppressions require explicit justification
- **Technical Debt**: Intentional shortcuts MUST be documented with TODO comments, tracked, and addressed within two release cycles

**Rationale**: High code quality reduces maintenance burden, improves collaboration, and ensures long-term project sustainability. Self-documenting code accelerates onboarding and reduces knowledge silos.

### II. Test-Driven Development (NON-NEGOTIABLE)

Test-Driven Development is MANDATORY for all feature work:
- **Red-Green-Refactor Cycle**: Write failing tests first → Implement minimal code to pass → Refactor for quality
- **Test Coverage**: New features MUST achieve minimum 80% code coverage; critical paths MUST reach 100%
- **Test Types**: Projects MUST include unit tests (fast, isolated), integration tests (component interactions), and contract tests (API boundaries)
- **Tests as Specification**: Acceptance tests written from spec.md user stories MUST serve as executable documentation
- **Continuous Testing**: Tests MUST run on every commit; failing tests block all merges

**Rationale**: TDD ensures requirements are testable, catches regressions early, and produces verifiable specifications. The discipline prevents over-engineering and maintains clear feature boundaries.

### III. User Experience Consistency

All user-facing interfaces MUST provide consistent, predictable experiences:
- **Design System**: UI components MUST follow established design patterns, typography, spacing, and color schemes
- **Interaction Patterns**: Similar actions MUST behave identically across all interfaces (keyboard shortcuts, gestures, workflows)
- **Error Handling**: User-facing errors MUST be actionable, non-technical, and guide users toward resolution
- **Accessibility**: Interfaces MUST meet WCAG 2.1 Level AA standards (keyboard navigation, screen readers, color contrast)
- **Documentation**: User-facing features MUST include quickstart guides and example workflows

**Rationale**: Consistent UX reduces cognitive load, accelerates user proficiency, and improves accessibility. Predictable patterns minimize support requests and increase user satisfaction.

### IV. Performance Requirements

All features MUST meet measurable performance standards:
- **Response Time**: User-initiated actions MUST provide feedback within 100ms; operations MUST complete within 1 second or show progress indicators
- **Resource Efficiency**: Applications MUST operate within defined memory budgets (documented in plan.md per feature); memory leaks are blocking issues
- **Scalability**: Backend services MUST handle 10x current load without degradation; load testing required before production deployment
- **Optimization**: Performance regressions >10% MUST be justified; optimizations MUST be measured, not assumed
- **Monitoring**: Production systems MUST emit performance metrics (latency, throughput, error rates) for observability

**Rationale**: Performance directly impacts user satisfaction and operational costs. Proactive performance engineering prevents technical debt and ensures graceful scaling.

## Development Standards

- **Version Control**: All work occurs on feature branches named `###-feature-name`; main branch MUST always be deployable
- **Documentation**: Features MUST include specification (spec.md), implementation plan (plan.md), and task breakdown (tasks.md) per Speckit templates
- **Dependencies**: New dependencies require justification and approval; prefer established, maintained libraries
- **Configuration**: Environment-specific values MUST be externalized; secrets MUST never be committed
- **Logging**: Structured logging MUST capture actionable context (request IDs, user actions, error traces) without exposing sensitive data

### Phase Workflow

- **Phase Completion Check**: Before completing any phase (Foundational, User Story implementation, etc.), verify alignment across all artifacts—code MUST match specifications, documentation MUST reflect implementation, tests MUST cover acceptance criteria
- **Pre-Phase Commits**: Commit changes to version control before starting a new phase to establish clear checkpoints and facilitate rollback if needed
- **Pre-Commit Validation** (MANDATORY): Before committing any code changes, the following MUST be executed and pass:
  - Code formatting (per project style guide)
  - Code linting (zero warnings policy)
  - Unit tests (all existing tests must pass)

## Quality Gates

Before ANY feature is merged:

1. **Constitution Compliance**: Changes MUST align with all four core principles
2. **Tests Pass**: All automated tests (unit, integration, contract) MUST pass
3. **Coverage Met**: Code coverage MUST meet or exceed 80% threshold
4. **Performance Verified**: New features MUST meet response time and resource efficiency requirements
5. **Code Review Approved**: Minimum one approving review from maintainer
6. **Documentation Complete**: User-facing changes MUST include updated documentation

## Governance

- **Authority**: This constitution supersedes all other development practices and guidelines
- **Amendments**: Constitution changes require:
  - Documented rationale for the change
  - Approval from project maintainers
  - Migration plan for impacted code/processes
  - Version bump per semantic versioning rules (see below)
- **Versioning**: Constitution follows MAJOR.MINOR.PATCH:
  - MAJOR: Backward-incompatible principle removals or redefinitions
  - MINOR: New principles, sections, or material expansions
  - PATCH: Clarifications, wording fixes, non-semantic changes
- **Compliance Reviews**: Project maintainers MUST audit compliance quarterly and address violations
- **Runtime Guidance**: For agent-specific development workflows, refer to `.github/agents/` and `.github/prompts/` for Speckit command execution patterns

**Version**: 1.1.0 | **Ratified**: 2026-01-07 | **Last Amended**: 2026-01-07
