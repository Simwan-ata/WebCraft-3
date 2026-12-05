# Visual design and design systems

Parts: A direction table and foundations (quick reference) - B visual design standards, including the human-directed evaluation rubric (section 11) - C design system standards. Starter code: `assets/tokens-rtl-starter.css` (pairs in `assets/tokens-pairs.json`, verified with `scripts/contrast_check.py`).

## Part A - Direction table and foundations

Contents: 1 Direction - 2 Anti-slop rules - 3 Foundations (hierarchy, grid, type, colour, dark mode, icons, imagery, data-viz) - 4 Checks - 5 Design system - 6 Persian notes.
Behaviour of screens: `domains/ui-ux-interaction-motion.md`. Starter code: `assets/tokens-rtl-starter.css` (colour pairs in `assets/tokens-pairs.json`, verified with `scripts/contrast_check.py`).

### 1. Direction (explore only when it helps; never force a style)
Compare 2-3 relevant directions for this product, each with: character, strengths, limits, best-fit contexts, and how it would look on one real screen of the project.

| Direction | Strength | Limit / risk | Fits |
|---|---|---|---|
| Minimal / Swiss-inspired | Clarity, speed, timelessness | Can feel cold; needs excellent type and spacing | Corporate, B2B, content |
| Editorial | Hierarchy, reading comfort, personality | Needs real content and type craft | Media, portfolios, culture |
| Corporate / institutional | Trust, familiarity | Generic if undifferentiated | Industrial, finance, government |
| Data-dense enterprise | Efficiency, scanning | Visual fatigue; needs density modes | Dashboards, ops tools |
| Neo-brutalist | Memorable, bold | Legibility and trust risk for conservative audiences | Creative, youth brands |
| Glassmorphism | Depth, modern feel | Contrast/legibility risk, GPU cost | Accents on rich backgrounds only |
| Neumorphism | Soft tactility | Weak affordance, poor contrast | Rarely appropriate |
| Fluent/Material-inspired | Proven component behaviour | Looks like the platform | Product UI needing familiarity |
| Immersive | Emotion, storytelling | Performance, accessibility, fallback | Campaigns, showcases |

**Art-direction decision card** (class B/C when visual direction is open): for each candidate direction state audience fit, trust signal, content fit, accessibility risk, performance cost, RTL/Persian fit, implementation cost, and one sentence on the deliberate risk. Compare in a table, recommend one, and show how it would look on **one real screen of this product** (not a generic template).

**Design-system starter card** (produce before high-fidelity UI for a new product or major visual track; keep short):
1. Chosen direction + one-line why
2. Colour roles (bg, surface, text, accent, danger) with contrast intent — prefer tokens from `assets/tokens-rtl-starter.css` when starting
3. Type pairing intent (display / body / mono) and Persian glyph note if RTL
4. Density (spacious marketing vs dense app)
5. Motion stance (none / subtle / meaningful only)
6. Explicit anti-patterns rejected for this product
7. One reference product or pattern the direction resembles — and one way this product should differ

Persist only if the user accepts: a short design-system MASTER note in the project (path agreed with the user, e.g. design-system/MASTER.md) so later sessions do not drift. Page-level overrides optional.

**Deliverable style:** rationale tied to this product + concrete example (layout sketch, token set or adapted pattern) + clear accept/adjust options.

**Rule priority for visual decisions** (higher wins when in conflict):
1. Accessibility and legibility (contrast, focus, text size)
2. Task clarity and hierarchy for the primary action
3. RTL / Persian correctness when the product uses Persian
4. Performance and reduced-motion
5. Distinctiveness grounded in subject and audience
6. Decorative style

### 2. Anti-slop rules (mandatory)
Do not default, without product-specific justification, to: Inter/system font + purple-to-blue gradient + oversized nested rounded cards; a hero that is only a big number + small label + gradient; identical icon-title-paragraph card grids in every section; decorative glass/neumorphic surfaces with no function; decoration-only motion that ignores `prefers-reduced-motion`; stock imagery as filler.
Instead: ground palette, type and layout in the subject and audience; take one deliberate, explainable aesthetic risk; let hierarchy, spacing and typography carry the design; use real content and real imagery or diagrammatic solutions.

### 3. Foundations
- **Hierarchy:** 3 levels of emphasis are usually enough; one primary action per view; test with the squint test.
- **Grid and spacing:** 4 px base; scale 4/8/12/16/24/32/48/64; vertical rhythm from tokens; consistent gutters; align to the grid before decorating.
- **Type:** scale 1.2 (dense UI) or 1.25-1.333 (editorial/marketing); body 16-17 px; line-height 1.5-1.6 Latin, 1.8-2.0 Persian; measure 60-75 characters (Persian ~45-65); two families at most (one family covering Persian + Latin is often best); weights from the family, never faux bold/italic. Pair by contrast of role (display vs text), not by novelty.
- **Colour method:** start with a neutral ramp, add one brand hue, then semantic roles (text, surface, border, accent, ok/warn/danger, each with text-safe and fill variants). WCAG 2.2 AA is the target (4.5:1 body, 3:1 large text and UI components, 3:1 control boundaries); verify with `scripts/contrast_check.py`. Never use colour alone for meaning.
- **Dark mode:** a designed variant, not an inversion: desaturate brand colours, express elevation by lighter surfaces, recheck every pair.
- **Elevation/surfaces:** 2-3 shadow levels; borders often communicate structure better than shadows in dense UI; blur/glass only where it has a function and a fallback.
- **Icons:** one set, consistent stroke (1.5-2 px), sizes 16/20/24, labelled when meaning is not universal; directional icons mirror in RTL.
- **Imagery:** art-direct crop, ratio, treatment and colour; real product/project photos beat stock; if none exist, say so and design typographically or diagrammatically; always provide alt text appropriate to purpose.
- **Data visualisation colour:** categorical <= 6 hues and colour-vision-safe; sequential/diverging scales for magnitude; direct labels over legends; non-colour encodings (shape, pattern, label) for status.
- **Density modes** for data products (comfortable/compact) via tokens.

## Part B - Visual design standards and rubric

Visual design translates product intent, audience and content into a coherent, legible and distinctive appearance. It is not decoration applied after the structure is fixed.

Every major visual decision should be explainable in terms of hierarchy, task support, brand character or accessibility. Aesthetic novelty without purpose is noise.

### 1. Starting point — context before style

Before choosing a visual direction, establish:

- Product character and brand constraints
- Primary audience and the emotional register that fits them
- Dominant content types (text-heavy, data-dense, image-led, form-led…)
- Primary user tasks on key screens
- Accessibility and performance budgets that constrain expression
- Language and direction (especially Persian / RTL)

If these are unclear, state safe assumptions and proceed; do not invent a brand story or fake social proof.

### 2. Art-direction thesis

For any substantial visual work, write a short thesis (3–6 sentences) that links:

- Subject and brand character
- Audience expectations
- Content and task priorities
- Typography, colour, composition and motion choices
- One or two deliberate distinctive decisions and why they serve the product

This thesis becomes the reference for later consistency checks and for resisting generic AI defaults.

### 3. Direction exploration

When exploring style, present 2–3 relevant directions. For each include:

- Character (how it feels)
- Strengths
- Limits and risks (legibility, performance, accessibility, maintenance, cultural fit)
- Best-fit contexts
- A concrete sketch of how it would appear on one key screen of *this* product

Then recommend one direction with a clear rationale tied to the thesis. Do not force a fashionable style onto a product that does not need it.

Common directions to consider when relevant: restrained editorial, Swiss-inspired clarity, calm corporate, data-dense enterprise, expressive portfolio, neo-brutalist, soft product, immersive, etc. Treat glassmorphism, neumorphism and heavy gradient aesthetics as high-risk choices that require explicit justification.

### 4. Anti-slop rules (mandatory)

Do not default to these patterns without product-specific justification:

- Inter / system font + purple-to-blue gradient + oversized rounded cards nested inside cards
- Hero that opens only with a large number + small label + gradient accent
- Identical icon + title + short paragraph cards repeated across every section
- Decorative glass, blur or soft neumorphic surfaces that serve no functional purpose
- Motion used only for decoration and ignoring `prefers-reduced-motion`
- Arbitrary asymmetry or “handmade” noise added to appear authentic
- Invented metrics, logos or testimonials as visual filler

Instead:

- Ground palette, type and layout in subject matter and audience
- Make one deliberate aesthetic commitment that can be explained in one sentence
- Prefer strong hierarchy, spacing and typography over surface effects
- Use real or honestly labelled content
- For Persian: choose fonts with proper glyphs and digits, increase line-height, and rely on logical properties

### 5. Core visual systems

**Typography**  
Establish a clear scale, weight range and line-height strategy. Match reading size and measure to the language. Persian and Arabic typically need more line-height and careful font selection. Avoid using display sizes for body text.

**Colour**  
Build from meaning and hierarchy first (text, surfaces, interactive, feedback, brand). Ensure WCAG 2.2 contrast (4.5:1 normal text, 3:1 large text and UI components). Do not rely on colour alone to convey state.

**Spacing and layout**  
Use a consistent spacing scale and grid. Hierarchy should remain readable in a squint test. One primary action per view is the default goal.

**Surfaces and elevation**  
Use border, shadow and blur only when they clarify structure or interactivity. Decorative depth that reduces contrast is a defect.

**Imagery and iconography**  
Prefer purposeful images and icons. Avoid generic stock that could belong to any product. Icons should be recognisable at the size used and paired with text when meaning is not universal.

**Motion**  
Support hierarchy, state change and continuity. Always provide a reduced-motion path.

### 6. Responsive visual behaviour

- Define how hierarchy, type size, spacing and image treatment change across breakpoints.
- Content priority may shift; do not simply scale a desktop composition down.
- Test that primary actions remain prominent and reachable on small screens.

### 7. RTL and Persian visual considerations

- Use logical properties (`margin-inline`, `padding-inline`, `inset-inline`, `text-align: start`…).
- Mirror only direction-sensitive icons.
- Verify that type scale, line length and vertical rhythm still work with Persian script.
- Check mixed-direction content (English terms, numbers, URLs) inside Persian text.
- Ensure focus rings, underlines and interactive affordances remain clear in RTL layouts.

### 8. Quality checks

- Hierarchy readable when squinted; primary action obvious.
- Contrast meets WCAG 2.2 AA at minimum.
- Spacing and type derived from a coherent system, not ad-hoc values.
- No critical information conveyed by colour alone.
- Imagery and icons support meaning rather than fill space.
- Reduced-motion alternative exists for meaningful animation.
- Major decisions are illustrated with a concrete example for *this* product.

### 9. Deliverable expectations

When presenting visual direction or UI:

1. Art-direction thesis (short).
2. Rationale linked to audience, content and task.
3. Recommended direction with 1–2 concrete screen-level examples.
4. Token or foundation notes (type, colour, spacing) when useful.
5. Explicit list of generic patterns deliberately avoided.
6. Open questions and accept / adjust options for the user.
7. Accessibility and RTL notes specific to the proposal.

### 10. Acceptance criteria

Visual design work is ready to guide implementation when:

- [ ] A clear thesis connects style choices to product context.
- [ ] Hierarchy and primary actions are legible.
- [ ] Contrast and basic accessibility constraints are respected.
- [ ] States that affect appearance (hover, focus, error, disabled…) are considered.
- [ ] RTL / Persian implications have been addressed where relevant.
- [ ] Generic AI-default patterns have been consciously avoided or justified.
- [ ] Concrete examples exist for key screens, not only abstract mood boards.

If the design still relies on lorem ipsum or invented social proof for critical evaluation, mark it as **Incomplete for content-sensitive review**.

### 11. Human-directed design evaluation rubric (independent, evidence-based)

Score only when a concrete rendered or high-fidelity artifact exists. Otherwise mark **Not assessed**. Scores are 0–3 per dimension. A numeric total is optional and must never conceal a critical defect.

| Dimension | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| **Context fit** | Generic, could be any product | Weakly contextual | Clearly tailored to audience/task | Deeply reflects audience, task and brand character |
| **Art-direction coherence** | Contradictory or absent | Inconsistent | Coherent | Distinctive and consistently executed |
| **Content authenticity** | Invented metrics, fake logos, filler | Mostly generic copy | Specific and credible | Real, useful, well-structured content |
| **Composition** | Repetitive template (hero + 3 cards + gradient CTA) | Limited variation | Purposeful hierarchy | Strong rhythm serving content and task |
| **Interaction purpose** | Decorative / unclear controls | Partly purposeful | Clear feedback and states | Elegant, accessible, task-enhancing |
| **Reference integrity** | Copies distinctive work / unclear provenance | Weak adaptation | Patterns adapted responsibly | Clear provenance and independent synthesis |
| **Anti-slop compliance** | Multiple banned defaults present | Some defaults without justification | Defaults avoided or justified | Deliberate distinctive choices, no generic AI aesthetic |

#### How to apply

1. Inspect the **rendered output** (browser or static HTML), not only the model’s description.
2. Record one concrete example (screenshot path, page, or component) for every non-zero score.
3. Flag any invented social proof, metrics or logos as automatic content-authenticity failure.
4. Compare against the project’s own art-direction thesis when one exists.
5. For multi-page work, check consistency of type, space, colour and component behaviour across pages.

#### Required review output for substantial visual work

1. Art-direction thesis  
2. Context-specific choices and rationale  
3. Generic patterns deliberately avoided  
4. User-supplied creative decisions preserved  
5. Rubric scores with evidence pointers  
6. Limitations and unresolved questions  

This rubric evaluates **observable design quality**. It is not a claim that work was “human-made”.

## Part C - Design system standards

A design system is a maintained set of decisions — tokens, components, patterns and documentation — that makes consistent, accessible product UI faster to build and safer to change. It is not a component library alone, and it is not a visual style guide disconnected from behaviour.

### 1. When a system is warranted

- Multiple screens or products must stay coherent over time.
- More than one person implements UI.
- Accessibility, RTL or brand rules need a single source of truth.
- The cost of inconsistency already exceeds the cost of maintaining a small system.

For a single short-lived landing page, a lightweight token set plus a few well-specified components is usually enough. Do not force a full system onto a one-off artefact.

### 2. Layers

Build in this order; each layer depends on the one above it:

1. **Primitive tokens** — raw values (colour palette, font scales, spacing units, radii, elevation, motion durations).
2. **Semantic tokens** — meaning-based aliases (`color-text-primary`, `surface-card`, `border-subtle`, `focus-ring`, `space-section`). Prefer semantic tokens in components.
3. **Component tokens** — values specific to a component when needed.
4. **Components** — reusable UI pieces with defined anatomy, variants and states.
5. **Patterns** — recurring combinations (page headers, data lists, form layouts, empty states).
6. **Templates / page types** — higher-level compositions.
7. **Documentation** — how and when to use each piece, including accessibility and RTL notes.

### 3. Token principles

- Tokens are the single source of truth. Hard-coded values in components are defects unless explicitly temporary.
- Name for meaning, not appearance (`color-danger` not `color-red-500` at the semantic layer).
- Support light and dark (or other themes) as first-class variants when the product needs them; do not bolt dark mode on later by inverting colours.
- For Persian / RTL products, define logical properties and bidirectional behaviour from the first token draft (`margin-inline`, `padding-inline`, `inset-inline`, `text-align: start`, etc.).
- Record contrast pairs that must pass WCAG 2.2 AA and re-check after palette changes.

Starter reference in this package: `assets/tokens-rtl-starter.css` (semantic tokens, light/dark, logical properties, focus, reduced motion). Colour pairs are covered by `assets/tokens-pairs.json` and `scripts/contrast_check.py`.

### 4. Component specification minimum

For every component that is part of the system, document at least:

| Item | Content |
|------|---------|
| Purpose | What user job it serves |
| Anatomy | Sub-parts |
| Variants | Size, emphasis, tone, etc. |
| States | default, hover, focus-visible, active, disabled, loading, error (as applicable) |
| Tokens used | Semantic tokens, not raw values |
| Keyboard map | Tab, Enter, Space, Arrows, Escape… |
| ARIA | Role, name, properties when native semantics are insufficient |
| RTL behaviour | What flips, what does not |
| Content rules | Min/max length, wrapping, overflow |
| Do / Don’t | Common misuse |

Specify **one component fully** before specifying many. A complete Button or Text Field is more valuable than ten incomplete ones.

### 5. Accessibility and internationalisation inside the system

- Focus appearance is a system decision, not a per-screen afterthought.
- Reduced-motion alternatives belong in the motion tokens or component behaviour.
- Target sizes meet WCAG 2.2 minima.
- Components expose accessible names and correct roles.
- RTL is tested as a first-class mode, not a late mirror.
- Form components associate labels and errors correctly by default.

### 6. Governance and evolution

- Changes to foundational tokens are high-impact; treat them with care (ASES tiers apply when the system is shared).
- Deprecate rather than silently change public component APIs.
- Remove unused tokens and components; a smaller system is easier to trust.
- Document the decision log for non-obvious choices (`templates/documents.md` or equivalent).

### 7. Anti-patterns

- A large component library with no semantic tokens and inconsistent spacing.
- Dark mode implemented only by inverting a light palette.
- Components that look right but have no defined keyboard or screen-reader behaviour.
- Token names tied to specific screens or one-off brand campaigns.
- Treating the system as frozen artwork instead of a living product dependency.
- Forcing a full system onto a single short page when a few tokens would suffice.

### 8. Deliverable expectations

When proposing or extending a design system, provide:

1. Core semantic token set (table or list).
2. At least one fully specified component that consumes those tokens, including states and accessibility notes.
3. How the system supports the chosen visual direction and RTL / accessibility needs.
4. Adoption path (how an existing screen starts using it).
5. Open questions and known gaps.

### 9. Acceptance criteria

A design-system contribution is usable when:

- [ ] Semantic tokens exist and are preferred over raw values.
- [ ] At least one representative component is fully specified (variants, states, keyboard, ARIA, RTL).
- [ ] Contrast-critical pairs are identified and checked.
- [ ] Logical properties / RTL behaviour are defined where relevant.
- [ ] The system is small enough to maintain; unused pieces are not carried forward without reason.
- [ ] Documentation tells an implementer how to use the piece correctly, not only how it looks.

If components are delivered as visuals only, without behaviour or token binding, mark the system work as **Incomplete**.
