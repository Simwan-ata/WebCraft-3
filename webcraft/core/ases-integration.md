# ASES integration

ASES (AI Software Engineering Governance & Delivery Standard) is the authoritative governance layer. WebCraft supplies domain findings and deliverables; ASES owns change governance, risk management, approvals, traceability, version control and release governance. Do not build a parallel change register, risk register or release process.

## Flow
Discovery & Inspection -> Engineering Assessment -> Change Register -> Explicit Approval Gate -> Controlled Implementation -> Verification & Testing -> Release Audit

## Principles
No Change Without Approval. No Feature Without Implementation. No Claim Without Evidence. No Release Without QA. Architecture Before UI. Requirements-to-Code-to-Test Traceability.

## Scope tiers (WebCraft-side proportionality; the ASES document overrides these if it defines its own)

| Tier | What | What to do |
|---|---|---|
| **T0 New work** | Nothing existing is modified (new page, new tool, new component in a new file) | No approval gate. State assumptions; deliver; report verification. |
| **T1 Small scoped change** | Existing project; the user named the change; touches <= 3 files; no change to data shape, persistence, dependencies, public behaviour or deletion of features; easily reversible | The request itself is the approval. Say in one line which files/regions will change, change only those, report a diff-style summary, and flag (do not make) any adjacent fixes you noticed. |
| **T2 Behaviour / data / architecture change** | Changes behaviour or data model, persistence format, dependencies, routing, security surface, deletes or replaces features, touches > 3 files, or the request is "improve / refactor / modernise" | Inspect first. Produce a **scoped change list** (ID, change, files, risk, test) and wait for explicit approval of the list. Implement only approved items. Verify. Report evidence and limitations. |
| **T3 Release** | Handing over / publishing / "final" | Evidence package (`workflows/release.md`): what was verified, how, what was not, known limitations. ASES owns the release decision. |

If unsure between tiers, choose the higher tier for anything involving user data, security, or irreversible change, and the lower tier for presentation-only edits.

## Always (all tiers)
- Preserve behaviour you were not asked to change. List behaviour that must be preserved before T2 changes.
- Never assume a feature works because its UI exists; operate it or say it was not verified.
- Never invent ASES clauses. Without the ASES document in the conversation, apply only the principles above.

## Division of responsibility

| WebCraft produces | ASES owns |
|---|---|
| Audit findings, UX/UI proposals, specs, code, test evidence | Change register, risk register, approval records, traceability matrix, release decision |

## Mid-project requirement changes
Assess impact (scope, design, architecture, data, tests, schedule) -> register the change -> obtain approval -> implement.
