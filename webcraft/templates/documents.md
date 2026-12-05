# Document templates

Use the template that fits the project size; skip those the project does not need. Operational templates: `templates/quality-report.md`, `templates/change-list.md`.

## Product Brief
Use this template to create a shared, living understanding of what is being built and why. Keep statements evidence-based or clearly labelled as assumptions. Update the brief when major decisions change.

---

## 1. Identity

- **Product name:**
- **One-sentence purpose:**  
  (What it does and for whom, in plain language)

## 2. Problem and opportunity

- **Problem statement:**  
  (Who experiences what difficulty, in what context, and with what consequences)

- **Evidence for the problem:**  
  (Research, data, support tickets, sales input, observed behaviour — or explicitly “Assumption”)

- **Opportunity:**  
  (What becomes possible if the problem is reduced or removed)

## 3. Users

- **Primary users:**  
  (Roles or segments that must succeed)

- **Secondary users / stakeholders:**  
  (People who influence or are affected but are not the main actor)

- **Important exclusions:**  
  (Who this product is not primarily for)

- **Key characteristics or constraints of users:**  
  (Environment, device, language, literacy, access needs, frequency of use, etc.)

## 4. Outcomes

- **Primary user outcomes:**  
  (Observable results users should achieve)

- **Business / organisation objectives:**  
  (What success looks like for the organisation)

- **Success measures:**  
  (How we will know the outcomes are being achieved — qualitative and quantitative)

## 5. Critical user journeys

List the 3–7 journeys that must work well. For each:

| Journey | User goal | Entry points | Success looks like | Highest risks |
|---------|-----------|--------------|--------------------|---------------|
|         |           |              |                    |               |

## 6. Scope

- **In scope (this version):**
- **Explicitly out of scope:**
- **Future candidates (not promised):**

Be ruthless about exclusions. Unstated scope is a common source of failure.

## 7. Context and constraints

- **Platforms:** (web, mobile web, specific browsers, etc.)
- **Languages and direction:** (including RTL requirements)
- **Integrations:** (systems this product must talk to)
- **Regulatory, security or compliance constraints:**
- **Technical or operational constraints:**
- **Timeline or resource constraints that affect design decisions:**

## 8. Principles and non-negotiables

- **Design / product principles for this work:**  
  (Short list that will guide trade-offs)

- **Non-negotiables:**  
  (Accessibility baseline, performance budget, security requirements, brand rules, etc.)

## 9. Open questions and assumptions

| Item | Type (Question / Assumption) | Impact if wrong | Plan to resolve |
|------|------------------------------|-----------------|-----------------|
|      |                              |                 |                 |

## 10. Acceptance criteria for the product (high level)

- [ ] 
- [ ] 
- [ ] 

These should be testable at the product level, not only at the component level.

---

### Guidance for use

- Prefer short, precise statements over long narrative.
- Separate evidence from interpretation and from aspiration.
- When research is missing, write “Assumption: …” rather than presenting guesses as facts.
- Revisit the brief after major discovery or usability findings.
- This brief feeds information architecture, interaction design, visual direction and engineering priorities. Keep it aligned with those artefacts.

## Design Brief
- Product Context:
- Audience:
- Design Objectives:
- Brand Constraints:
- Visual Direction:
- Reference Patterns:
- Information Hierarchy:
- Page Inventory:
- Responsive Strategy:
- Accessibility Requirements:
- Interaction Principles:
- Validation Plan:

## Interaction Specification
Use one specification per meaningful interactive component or flow. Lightweight controls (basic links, simple buttons) may use a shortened form. Complex widgets, multi-step processes, destructive actions and anything involving data mutation or money require full detail.

**Component / Flow name:**  
**Product area:**  
**Version / date:**  
**Owner:**  

---

## 1. Purpose

- **User goal this interaction serves:**
- **Success looks like:**
- **Business or product importance (if relevant):**

## 2. Trigger and preconditions

- **How the interaction is initiated:**  
  (click, keyboard, touch gesture, system event, route change…)

- **Preconditions:**  
  (required data, authentication, permissions, previous steps)

- **Who can use it (roles / states):**

## 3. States

List all relevant states. At minimum consider:

| State | Appearance / behaviour summary | Notes |
|-------|--------------------------------|-------|
| Default | | |
| Hover | | |
| Focus | | |
| Active / Pressed | | |
| Disabled | | |
| Loading | | |
| Empty | | |
| Success | | |
| Error | | |
| Permission denied | | |
| Other (specify) | | |

## 4. State transitions

Describe what causes movement between states (user action, system response, timeout, error).

- 
- 

(Simple list or small diagram is fine.)

## 5. Feedback and timing

- **Immediate feedback (within ~100 ms):**
- **Progress indication (for waits ≳ 1 s):**
- **Completion feedback:**
- **Error feedback:**
- **Reduced-motion behaviour:**

## 6. Input methods

**Keyboard**
- Activation keys
- Focus behaviour (entry, trap, restore)
- Arrow / Home / End / Escape behaviour if applicable
- Expected order relative to surrounding content

**Pointer / mouse**
- 
**Touch**
- Target size considerations
- Gesture alternatives if any

**Other** (voice, etc. if relevant)

## 7. Error handling and recovery

- **What can go wrong:**
- **How the user is informed:**
- **How the user recovers:**
- **What data is preserved:**
- **Destructive consequences and confirmation rules:**

## 8. Accessibility

- **Role and accessible name:**
- **ARIA attributes (only if native semantics are insufficient):**
- **Focus management details:**
- **Live region / status announcements:**
- **Screen-reader expectations:**
- **Contrast and visibility of states:**
- **RTL / bidirectional notes:**

## 9. Content and microcopy

- Labels, instructions, error messages, empty-state guidance
- Tone and language requirements (including Persian / formal vs informal if relevant)

## 10. Acceptance criteria

Observable, testable conditions that prove the interaction works correctly:

- [ ] 
- [ ] 
- [ ] 
- [ ] 

## 11. Test notes

- Suggested unit / component tests
- Suggested end-to-end or manual checks
- Accessibility checks required
- Edge cases to cover

## 12. Open questions and assumptions

| Item | Type | Impact |
|------|------|--------|
|      |      |        |

---

### Short form (for simple controls)

When the full template is disproportionate, capture at least:

- Purpose
- States that exist
- Keyboard behaviour
- Error / disabled behaviour
- Acceptance criteria

### Guidance

- Prefer clarity over length.
- Link to related screens or flows instead of duplicating entire page descriptions.
- Keep this specification aligned with the actual implementation; update it when behaviour changes.
- If behaviour is still undecided, mark the specification as **Draft — behaviour not final** rather than ready for build.

## Architecture Decision Record (ADR)
- Context:
- Decision:
- Status:
- Constraints:
- Assumptions:
- Alternatives:
- Evaluation Criteria:
- Rationale:
- Trade-offs:
- Risks:
- Mitigations:
- Validation:
- Related Requirements:

## Handover Document
- Product Scope:
- Architecture:
- Routes:
- Components:
- Data Model:
- Integrations:
- Configuration:
- Build Instructions:
- Run Instructions:
- Test Instructions:
- Security Notes:
- Accessibility Notes:
- Known Limitations:
- Test Evidence:
- Maintenance Instructions:
- ASES Governance References:

## Decision log (delegated or long projects)
| # | Decision | Reason (evidence or constraint) | Alternative rejected | How to reverse | Status (decided by delegation / approved by user) |
|---|---|---|---|---|---|
| D-01 | | | | | |

Facts the user stated are recorded separately from assumptions. Show this log at delivery, not after every step.
