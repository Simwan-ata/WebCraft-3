# Release and handover workflow

ASES remains responsible for release governance and the release decision; WebCraft supplies evidence and states plainly what is verified and what is not.

**Prepare:** build evidence, test results (rung of the verification ladder reached), known limitations, security findings, accessibility findings, performance findings, migration considerations, vendored assets and licences, external hosts contacted (`scripts/external_hosts_scan.py`), backup/restore proof, rollback plan.
**Pre-release checklist:** audit report without High findings (`scripts/webcraft_audit.py`); keyboard and screen-reader pass done or listed as not done; real browsers/devices tested or listed; numbers reconciled with source; import/export round-trip; RTL checklist when Persian; dependency audit; licences checked; run/test/build instructions verified from a clean checkout.
**Handover:** `templates/documents.md` (Handover Document): scope, architecture, routes, components, data model, integrations, configuration, build/run/test steps, security and accessibility notes, known limitations, test evidence, maintenance, ASES references.
**Never claim** deployment, compatibility, security or WCAG compliance without evidence; "not verified" is an acceptable and valuable statement.

## Release gates (all must be answered, even if the answer is "not done")
| Gate | Evidence |
|---|---|
| Scope | Approved change list or Product Brief matches what is shipped; no unapproved extras |
| Function | Every visible control operated; calculations reconciled; import/export round-trip |
| Quality | Audit report attached; no open Critical/High; Medium accepted explicitly |
| Accessibility | Keyboard pass + one screen reader named, or listed as not done |
| Security/privacy | Data classes listed; no secrets in client; dependency audit; external hosts justified |
| Performance | Budget vs measured (lab or field, state which); throttled-network run |
| Compatibility | Browsers/devices actually tested, listed by name and version |
| Operations | Backup + tested restore; rollback plan; monitoring/error tracking; owner named |

## After release
Smoke-test production within minutes (login, one core journey, one write path); watch errors and key metrics for the first days; keep the previous version deployable; version files and keep a changelog (what changed, what was verified, known issues); schedule the first maintenance review (dependencies, content freshness, certificates/domains).

## Extended - Release readiness standard (WF-13)

WebCraft supplies evidence. **ASES owns the release decision** and governance. Do not claim deployment, compatibility or WCAG compliance without evidence.

### 1. Pre-release evidence pack

Assemble:

1. **Build identity** — version, commit, environment  
2. **Critical journey results** — browser E2E or documented manual browser tests (`domains/testing-quality.md` §3)  
3. **Accessibility** — automated results + manual scope  
4. **Performance** — budget status; lab/field labelled  
5. **Security surface** — authz, secrets, dependency advisories worth noting  
6. **Data / migration** — migration list, rollback intent, backup posture if data changes  
7. **Known limitations** — explicit  
8. **Handover** — `templates/documents.md` when operators or another team take over  

### 2. Visual readiness

- Key pages captured at agreed viewports  
- No unresolved critical visual-regression or rubric failures on primary surfaces  
- No fabricated social proof in release content  

### 3. Operational readiness (post-release lifecycle)

Release is not only “code is live”. Confirm or mark **Not verified**:

| Area | Questions |
|------|-----------|
| Monitoring | How will failure be detected? Who is alerted? |
| Rollback | How to revert app + data migrations? |
| Backup / restore | Last successful restore test (date) or Not verified |
| Support path | How users report issues; expected response |
| Dependency maintenance | Who tracks security advisories after release |
| Config / secrets | Where they live; rotation ownership |

### 4. Change and version management after release

- Follow ASES tiers for hotfixes vs planned changes  
- Prefer small reversible changes; pair migrations with compatibility windows  
- Record decisions in change list / decision log templates when T2+  
- Do not silently break API contracts relied on by clients  

### 5. Production incident posture

When production fails:

1. Contain (rollback, feature flag, disable path)  
2. Preserve evidence (logs, version, time window)  
3. Fix with explicit scope and test appropriate to risk  
4. Note residual risk and follow-up  

WebCraft may assist diagnosis and fix design; it must not invent log lines or claim access it does not have.

### 6. Honesty gate before “ready”

- [ ] Critical journeys verified at stated scope  
- [ ] Failed/skipped checks listed  
- [ ] Migrations and rollback intent stated if data changes  
- [ ] Operational items above confirmed or **Not verified**  
- [ ] No claim of deployment until the actual deploy path has been used and observed  

ASES release approval remains external to this checklist.
