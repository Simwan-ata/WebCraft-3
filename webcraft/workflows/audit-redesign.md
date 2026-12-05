# Audit and redesign workflow (existing projects)

Existing behaviour is protected until a change is approved. ASES owns governance (`core/ases-integration.md`).

## A. Audit
0. Run static scripts on the real files and record results **with their limits**: `scripts/webcraft_audit.py` (or the individual `dead_ui_scan.py`, `rtl_lint.py`, `a11y_static_check.py`, `external_hosts_scan.py`, `contrast_check.py`). They find mechanical defects only.
1. Inspect the actual source (open files; never infer from names or screenshots).
2. Inspect architecture: structure, entry points, build, state, routing.
3. Inventory features: for each, implemented / partial / UI-only.
4. Examine persistence, data structures, integrations, dependencies.
5. Evaluate usability, accessibility, performance, security, data integrity, maintainability (visual, UX, functional, engineering dimensions - `domains/testing-quality.md`).
6. Record findings: ID, evidence, severity (critical, high, medium, low), impact, recommendation. Distinguish verified findings from suspicions; list what could not be checked.
7. List behaviour that must be preserved.
8. Propose changes through the ASES flow: tier T2 for behaviour/data/architecture changes (scoped change list `templates/change-list.md`, explicit approval); presentation-only requests the user named explicitly are T1.
Report with `templates/quality-report.md`: tests executed, tests not executed, environment, limitations. Never report a pass for anything not actually checked.

## B. Redesign
1. Baseline: current behaviour, screens, data, performance, known defects.
2. Identify behaviour and data that must survive; define preservation requirements.
3. Separate visual changes from functional changes; never mix them in one unreviewable step.
4. Scoped change proposal -> register (ASES) -> explicit approval.
5. Implement the approved scope only.
6. Regression-test against the baseline; report differences honestly.

## C - Quality audit standard (WF-12)

Structured audit of an existing site, app or release candidate. Output: `templates/quality-report.md` aligned with `core/truthfulness-protocol.md`.

### 1. Scope definition

- Product area and version / commit / URL  
- Environment (production, staging, local)  
- In-scope journeys and pages  
- Explicit out-of-scope items  

### 2. Dimensions to evaluate

| Dimension | Primary methods |
|-----------|-----------------|
| Visual | Rendered pages, rubric in `domains/visual-design-systems.md` §11, cross-page consistency |
| Experience | Task walkthrough, feedback and recovery |
| Functional | Browser E2E or scripted manual journeys; forms; permissions |
| Accessibility | axe-core (or equivalent) + keyboard + optional screen-reader smoke |
| Responsive | Narrow and wide viewports on critical journeys |
| Performance | Budget check / Lighthouse or field note; lab vs field labelled |
| Security (surface) | Authz smoke, XSS sinks, dependency note, sensitive data in client |
| Data integrity | Create/read/update persistence; export integrity when relevant |
| Maintainability | Structure, tokens, obvious coupling (engineering review) |

### 3. Finding format

Each finding: ID, evidence, severity (critical / high / medium / low), impact, recommendation.

### 4. Mandatory honesty sections

- Tests executed (with environment)  
- Tests not executed  
- Limitations  
- Residual risks  

Do not mark Pass for anything not actually checked. Mechanical scanners (`scripts/webcraft_audit.py` and related) are heuristics — report their output and their limits.

### 5. Exit criteria

Audit is complete when the Quality Report can be handed to a release decision-maker who was not present and still understands what is safe, what is broken, and what was never tested.
