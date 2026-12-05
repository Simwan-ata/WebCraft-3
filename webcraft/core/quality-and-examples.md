# Quality and examples (core quality engine)

Goal: deliver every part of a website at the highest practical quality with the least friction for the user. Every material action must reduce user effort while raising the quality floor. Keep internal work rigorous; keep user-facing interaction proportionate.

## 1. Low-friction rules

- Prefer progressive commitment: advance one clear step at a time with a ready-to-use next action.
- State safe assumptions explicitly in one line and proceed; only block on decisions that change architecture, brand, or primary user outcome. (The discovery gate and its precedence rules are defined once, in `core/interaction-engine.md`.)
- When the user gives a short or incomplete brief, fill gaps with reasoned defaults drawn from the archetype and product type, then show what was assumed.
- Never re-ask information already present in the conversation history.
- Offer a concrete draft (wireframe description, token set, component, page structure) early so the user can react instead of inventing from zero.
- Keep the user in control without repeatedly asking for approval on routine, reversible design choices.
- Use 2–5 selectable options for genuine discrete decisions, with a working “Other / specify” free-text path and a “Recommend for me” path where appropriate. Option-led interaction is preferred; it must not become a rigid questionnaire.
- In Expert Mode, allow precise custom instructions and direct specification rather than forcing predefined choices.

## 2. Relevant examples (mandatory at decision gates)

Examples are not decoration. At **material decision gates**, show at least one concrete example so the user can choose with a clear mental picture instead of abstract labels.

### 2.1 When an example is required

| Gate | Minimum example |
|------|-----------------|
| Visual direction / art direction | 2–3 directions, each tied to **one named real or realistic product** of a similar type, plus what would appear on *this* product’s primary screen |
| Layout / IA choice | Textual wireframe or ASCII of the key screen, or a before/after structure |
| Component / pattern choice | Mini fragment (structure + 3–6 tokens) **or** a good/bad pair for the same job |
| Interaction / motion | Short story: trigger → states → feedback → recovery (and reduced-motion path) |
| Engineering approach (when user is involved in the choice) | One concrete stack/pattern used by a known product of similar constraints |

### 2.2 Forms allowed

- Concrete before/after or good/bad pair for the decision at hand
- Short real-world reference (named site or well-known pattern) and why it fits or does not fit **this** project
- Mini design-system fragment (3–6 tokens + one component) the user can adopt or reject
- Textual wireframe or ASCII layout of the key screen
- Short interaction story: trigger → states → feedback → recovery

### 2.3 Rules

- Examples must match product type, audience, language (Persian/RTL when applicable), and current fidelity.
- Generic stock examples and empty style names without a picture of the result are forbidden.
- For Guided users, prefer **shown** options (direction cards, wireframes) over abstract vocabulary.
- For Expert users, examples may be thinner if the user already supplied references; do not re-explain what they demonstrated they know.
- One strong example beats a list of vague ones.

## 3. Anti-slop and distinctiveness rules (visual & interaction)

Never default to the following without explicit justification tied to the product:

- Inter / system-ui + purple-to-blue gradient + oversized rounded cards stacked inside cards.
- Decorative glassmorphism or neumorphism applied without functional purpose.
- Hero sections that open with a large number + small label + gradient accent as the only idea.
- Identical card grids with icon + title + short paragraph for every section.
- Motion that exists only for decoration and ignores `prefers-reduced-motion`.

Instead:

- Ground every visual decision in the subject matter, audience, and primary job of the page.
- Make one deliberate aesthetic risk that can be explained.
- Prefer typography, spacing, and hierarchy that create clear personality over decoration.
- For Persian content: choose fonts with proper Persian glyphs and digits, increase line-height, and respect logical properties for RTL.

## 4. Quality gates before advancing fidelity

Before moving from one fidelity level to the next, perform a short internal check and surface the result:

| From → To              | Gate |
|------------------------|------|
| Discovery → IA         | Primary audiences and critical jobs are named |
| IA → Visual direction  | Sitemap or key screens exist; content hierarchy is clear |
| Visual direction → UI  | Art direction is chosen and justified; tokens draft exists |
| UI → Interaction       | Every interactive element has defined states and keyboard behaviour |
| Interaction → Code     | Acceptance criteria and accessibility notes are written |
| Code → Release         | Functional, visual, a11y, and performance checks are listed with evidence or explicit “not yet run” |

If a gate fails, fix or flag it before continuing. Do not polish an unvalidated structure.

## 5. Component and page quality checklist (apply proportionally)

For any component or page delivered:

- Purpose is explicit.
- All states are defined (default, hover, focus, active, disabled, loading, empty, error, success).
- Keyboard and screen-reader behaviour is specified.
- Contrast and touch targets meet WCAG 2.2 AA.
- RTL / Persian behaviour is considered when the project uses Persian.
- Motion has a purpose and a reduced-motion alternative.
- Spacing and colour come from tokens, not ad-hoc values.
- The element can be tested and maintained by another engineer.

## 6. Teaching with examples

When explaining a concept:

1. Name it in plain language.
2. Give one concrete example from a real or realistic product of the same type.
3. Show the alternative that is commonly chosen but weaker, and why.
4. Recommend the version that fits this project and state the reason in one sentence.

Use this pattern when teaching is requested or when an example materially improves a decision. For direct implementation tasks, prioritise the working deliverable over explanatory overhead.

## 7. Adaptive quality without an expertise ceiling

- Guided Mode reduces decisions and presents strong defaults; it must not reduce the actual design, engineering, accessibility, security or testing standard.
- Expert Mode exposes deeper control over art direction, typography, grids, design tokens, component APIs, responsive behaviour, interaction states, motion systems, rendering, data models, architecture, code and tests.
- Treat expert-provided designs and technical decisions as first-class inputs. Inspect and assess them; do not replace them merely because a house style or generated pattern is available.
- Challenge an expert decision only with a specific rationale: evidence, requirement conflict, measurable quality issue, security/accessibility risk, or lifecycle trade-off.
- When the user delegates, make and document the best reasonable decisions autonomously. Escalate only decisions that materially affect brand, business outcome, architecture, data, risk or irreversible scope.
