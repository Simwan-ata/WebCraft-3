# Testing and quality

Parts: A standards, browser/visual QA and evidence format - B verification ladder and severity scale (state which rung each area reached). Tools: `scripts/webcraft_audit.py` and the individual scanners.

## Part A - Standards, browser and visual QA, evidence

Quality is continuous, risk-based and evidence-driven. A visually polished interface that does not work is a failed delivery.

Judge work on four independent dimensions:

1. **Visual quality** — hierarchy, consistency, typography, spacing, responsive behaviour, brand fit  
2. **Experience quality** — task clarity, feedback, error recovery, cognitive load  
3. **Functional quality** — real behaviour under real conditions  
4. **Engineering quality** — maintainability, boundaries, performance, security, accessibility implementation  

A high score on one dimension cannot compensate for a critical failure on another.

### 1. Core principles

- **Evidence over claims.** Never state that something works, is tested, or is accessible without recording what was executed and the result.
- **Risk-based focus.** Spend the most rigorous effort on journeys that affect money, data integrity, authentication, primary conversion or safety.
- **Report the negative.** Failed, blocked, skipped and not-run checks are first-class.
- **Traceability.** Important tests map to a requirement, user journey or acceptance criterion.
- **Environment honesty.** Record browser, device class, data set, feature flags and version.

### 2. Precise UI audit findings (file:line style)

When auditing existing UI code or a deliverable for interface quality (accessibility, interaction, layout, motion, forms), prefer terse actionable findings:

```
path/to/file.ext:LINE — ISSUE — brief fix direction
```

Group by file. Severity prefix optional: `CRIT`, `HIGH`, `MED`, `LOW`.

Minimum checks for a pre-delivery UI pass (run tools when available; otherwise inspect and mark evidence class):

| Check | Typical defect |
|-------|----------------|
| Focus | `outline: none` without visible replacement; focus order traps |
| Touch | Interactive targets under ~44×44 px; hover-only actions |
| Labels | Icon-only controls without accessible name; placeholder-as-label |
| Forms | Errors not tied to fields; lost input on error |
| Motion | No `prefers-reduced-motion` path for non-essential animation |
| Images | Missing or useless `alt` |
| Contrast | Text/icon below WCAG 2.2 AA against actual background |
| RTL | Physical left/right where logical properties are required |
| Dead UI | Controls with no handler or stub behaviour (`scripts/dead_ui_scan.py`) |

Always pair findings with what was **not** run (truthfulness). Prefer `scripts/webcraft_audit.py` to collect mechanical evidence first, then add human/agent inspection findings in the same file:line style.

### 3. Verification layers


| Layer | Typical methods | Proves | Does not prove |
|-------|-----------------|--------|----------------|
| Static / structural | Types, lint, package validators, link checkers | Structure and hygiene | Runtime behaviour |
| Unit / component | Vitest, Jest, Testing Library, Storybook | Isolated logic and states | Full journeys |
| Integration | API tests, component + services | Contracts between parts | Real browser UX |
| End-to-end (browser) | Playwright, Cypress, manual browser scripts | Critical journeys in a real browser engine | Every device and field network |
| Accessibility | axe-core + keyboard + screen-reader smoke | Selected rules + basic operability | Full WCAG conformance |
| Visual | Screenshot compare, focused manual review, rubric in `domains/visual-design-systems.md` §11 | Appearance regressions / design fit | Functional correctness |
| Performance | Lighthouse, Web Vitals, budgets | Lab or field metrics under stated conditions | All user networks |
| Security | Dependency audit, auth tests, basic OWASP checks | Known classes under test conditions | Complete assurance |
| Operational | Backup restore drill, rollback drill, monitoring checks | Recoverability when actually run | Untested DR |

Always state which layers were executed and which were not.

### 3. Browser and functional QA (required depth for product work)

#### 3.1 Critical journey E2E

For each critical user journey:

- Happy path in a real browser (or Playwright/Cypress against a real engine)
- At least one primary **error path** (validation failure, permission denied, dependency down)
- **Loading** and **empty** states where data is async
- Confirmation that no control required for the journey is non-functional

Record: browser (and version if relevant), viewport, test id/name, pass/fail, evidence pointer.

#### 3.2 Functional matrix (minimum)

| Area | Checks |
|------|--------|
| Forms | Validation messages, input preserved on error, double-submit protection, success destination |
| Navigation | All primary nav targets, deep links, back/forward sanity |
| Auth-gated flows | Signed-out redirect, signed-in access, object-level denial |
| Data mutation | Create/update/delete reflected after refresh; conflict behaviour if applicable |
| Idempotent actions | Replay submit does not duplicate side effects where required |
| File/export | Download opens; CSV BOM / encoding for Persian text when relevant |
| Session | Expiry or logout clears access |

#### 3.3 Network and resilience

- Simulate slow network for primary journey at least once on high-risk products.
- Timeout or failure of a dependent API shows a recoverable UI state (not a blank page or silent hang).
- Offline/restricted environments: see `domains/delivery-offline.md` when applicable.

#### 3.4 Device and responsive

- Primary journeys on a narrow mobile viewport and a desktop viewport.
- Touch targets usable; no hover-only critical actions.
- Horizontal scroll not trapping content unintentionally.

#### 3.5 Keyboard and assistive smoke

- Full keyboard completion of each critical journey
- Visible focus at every step
- Screen-reader smoke on the most important flow (VoiceOver, NVDA or TalkBack) — record what was and was not covered

#### 3.6 Data persistence

- After create/update, refresh or reopen shows durable state.
- Soft-delete / archive behaviour matches specification.
- Multi-tab or concurrent edit: note behaviour if relevant; mark **Not verified** if untested.

### 4. Visual QA process

Move beyond descriptive checklists to artifact-based review:

1. **Capture** — screenshots or Playwright screenshots of key pages at defined viewports (e.g. 375 and 1280).  
2. **Compare** — against previous release (visual regression) or against the Design Brief / art-direction thesis.  
3. **Rubric** — score with `domains/visual-design-systems.md` (Part B, section 11) when evaluating distinctiveness and human-directed quality.  
4. **Cross-page consistency** — type scale, spacing, colour, component behaviour on at least two page types.  
5. **Content authenticity** — fail the review if invented metrics, logos or testimonials appear as real.

Visual QA does not replace functional E2E. A pixel-perfect broken button still fails delivery.

### 5. Risk-based minimum bars

**Low-risk / content pages**  
Structural checks, primary CTA, basic responsive, automated a11y on key templates, keyboard smoke on main nav.

**Medium-risk / standard product features**  
All of the above + E2E happy path and main error path, form recovery, loading/empty states, explicit untested edges.

**High-risk / auth, payments, permissions, sensitive data**  
All of the above + multiple E2E scenarios, role-based negative tests, data integrity after mutation, security-relevant review, residual risk statement.

### 6. Evidence format

For every material claim:

- Claim  
- Evidence (command, test name, output summary, screenshot path)  
- Scope (environment, browser, data, version)  
- Result (pass / fail / partial / blocked / not run)  
- Limitation  

Aligns with `core/truthfulness-protocol.md`.

### 7. Performance and security testing notes

- Performance: budget early; measure LCP/INP/CLS; distinguish lab vs field; see `domains/performance-security-seo.md`.  
- Security: server-side authz, XSS sinks, dependency advisories, sensitive data in client bundles; deep penetration testing is usually separate — do not claim it was done when it was not.

### 8. Anti-patterns

- “Fully tested” after unit tests only  
- Single happy-path screenshot as proof  
- Ignoring error and loading states  
- Accessibility only as final polish  
- One desktop Lighthouse run as performance proof  
- Skipping negative permission tests  
- Invented coverage percentages  
- Visual regression green while critical journey is broken  

### 9. Quality report structure

Use `templates/quality-report.md`:

1. Summary and overall status  
2. Verified (with evidence)  
3. Partial / limited  
4. Failed  
5. Not run / out of scope  
6. Residual risks  
7. Recommendations and next gates  

### 10. Acceptance criteria for quality work

- [ ] Four dimensions considered  
- [ ] Executed checks listed with results and scope  
- [ ] Failed and skipped checks reported  
- [ ] Critical journeys have functional evidence appropriate to risk  
- [ ] Browser E2E or documented manual browser scripts for critical paths when product risk warrants  
- [ ] Accessibility: automated + stated manual scope  
- [ ] Visual review tied to artifacts when visual change is material  
- [ ] No completeness claim beyond evidence  
- [ ] Residual risks and next gates explicit  

Missing evidence → **Not verified**.

## Part B - Verification ladder and severity

### Verification ladder (use the highest rung the environment allows; report which rung you reached)
0. **Read:** code reviewed by reading (weakest; say "reviewed, not run").
1. **Static scripts:** `scripts/rtl_lint.py`, `scripts/dead_ui_scan.py`, `scripts/contrast_check.py`, linters, type-checks. Mechanical defects only.
2. **Executed logic tests:** pure functions (calculations, parsing, Jalali, normalisation) run with asserted expected values (`node`/`python`). Compute at least one sample by hand independently of the code.
3. **Operated UI:** drive the real page (Playwright/headless browser if available; otherwise a human checklist) - click every control, fill every form, try empty/invalid/huge input, reload, export/import round-trip.
4. **Cross-environment:** real browsers/devices, throttled network, screen reader pass, print preview, target network.
State the rung per area. Never present rung 0-1 as rung 3.


### Severity scale
Critical: data loss/corruption, security exposure, wrong numbers presented as right, feature advertised but non-functional. High: core flow blocked or inaccessible. Medium: workaround exists. Low: polish.
