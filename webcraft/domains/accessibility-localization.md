# Accessibility and localization

Parts: A standards and quality bar - B WCAG 2.2 quick reference (specific success criteria). Persian/RTL engineering: `domains/persian-rtl.md`.

## Part A - Standards and quality bar

Accessibility and localization are design and engineering constraints from the beginning, not final polish. A product that cannot be used by people who rely on keyboards, screen readers, or different languages and reading directions is incomplete.

Primary reference for accessibility: **WCAG 2.2**. Aim for AA as the default target unless a higher level is required by context or regulation.

### 1. Accessibility — non-negotiable foundations

- **Semantic HTML first.** Use native elements (`button`, `a`, `input`, headings, lists, `nav`, `main`, etc.) before reaching for ARIA.
- **Keyboard operability.** All functionality must be reachable and operable with a keyboard alone. Focus order must be logical.
- **Visible focus.** Focus indicators must be clearly visible and meet contrast requirements. Never remove focus outlines without a strong equivalent.
- **Accessible names.** Every interactive control needs an accessible name (visible label, `aria-label`, or labelled-by relationship).
- **Forms.** Labels are programmatically associated. Errors are identified, described, and linked to the relevant fields. Instructions are available.
- **Contrast.** Text and meaningful UI components meet WCAG contrast ratios (4.5:1 normal text, 3:1 large text and graphical objects).
- **Target size.** Interactive targets meet WCAG 2.2 minimum size (24×24 CSS pixels) and preferably larger for primary actions.
- **Motion.** Honour `prefers-reduced-motion`. Provide an equivalent experience with minimal or no motion.
- **Reflow and resize.** Content remains usable when text is enlarged and at common mobile widths without loss of information or functionality.
- **Status messages.** Important changes (errors, successes, loading) are communicated in ways assistive technologies can detect (e.g. live regions where appropriate).

Automated tools (axe-core, Lighthouse, etc.) catch only a subset of issues. Manual keyboard testing and basic screen-reader checks on critical journeys are required for any credible accessibility claim.

### 2. Testing expectations

| Level | What to do | What it proves |
|-------|------------|----------------|
| Automated | axe-core or equivalent on key pages | Selected technical rules |
| Keyboard | Full traversal of critical journeys, focus visibility, no traps | Operability without pointer |
| Screen reader smoke | VoiceOver / NVDA / TalkBack on primary flows | Basic announcement and navigation behaviour |
| Contrast & reflow | Check text, controls, 200–400% zoom / narrow viewports | Visual accessibility under change |
| Full audit | Formal WCAG evaluation | Higher confidence (usually specialist work) |

Never claim “WCAG compliant” or “fully accessible” on the basis of automated scans alone. Report exactly what was tested and what was not.

### 3. Common accessibility failures to prevent

- Icon-only buttons without accessible names
- Custom controls that ignore keyboard and ARIA patterns
- Modals that do not trap focus or restore focus on close
- Colour as the only indicator of state or meaning
- Focus order that jumps unpredictably
- Dynamic content updates that occur silently for assistive technology
- Disabled controls that give no explanation
- Text that disappears or becomes unreadable when enlarged
- Motion that cannot be reduced and causes harm

### 4. RTL and Persian support

True RTL support is architectural, not a late mirror.

**Document and direction**
- Set `lang` and `dir` correctly (`lang="fa"` and `dir="rtl"` for Persian pages).
- Handle mixed-direction content with `dir="auto"`, `<bdi>`, and careful component design.
- Test English terms, numbers, URLs and code inside Persian text.

**Layout**
- Prefer CSS logical properties (`margin-inline`, `padding-inline`, `inset-inline`, `border-inline`, `text-align: start/end`).
- Flex and grid behave correctly when direction changes; verify alignment and ordering.
- Mirror only icons that convey direction (arrows, back buttons). Do not mirror decorative or universal icons.

**Typography**
- Choose fonts with complete Persian glyph coverage and correct joining behaviour.
- Provide adequate line-height (Persian script often needs more than typical Latin defaults).
- Decide and document the policy for digits (Persian vs Latin) and stick to it consistently, or use `Intl` with `fa-IR` where appropriate.

**Components that commonly break in RTL**
- Tables, data grids, timelines
- Breadcrumbs, steppers, pagination
- Carousels and horizontal scrollers
- Charts and progress indicators
- Form layouts with side-by-side labels
- Navigation drawers and menus

Test these explicitly in RTL.

### 5. Localization beyond translation

- Externalise all user-facing strings.
- Support pluralisation and gender or other grammatical variation where the language requires it.
- Use proper date, time, number and currency formatting via `Intl` or equivalent.
- Avoid embedding text in images.
- Allow for text expansion (many languages need more space than English).
- Keep layout resilient to longer labels and different word lengths.
- Maintain a glossary for consistent terminology.

For Persian products, also consider:

- Formality level and tone appropriate to the audience
- Local conventions for addresses, phone numbers and identity fields
- Calendar system expectations when dates are central to the task

### 7. Anti-patterns

- Treating accessibility as a final audit instead of a design constraint.
- Relying solely on automated tools for accessibility claims.
- “RTL support” implemented only by forcing `direction: rtl` without logical properties or component testing.
- Hard-coded LTR spacing and positioning that breaks when direction changes.
- Placeholder-only labels or missing form instructions.
- Inventing accessibility scores or claiming compliance without evidence.

### 8. Deliverable expectations

When accessibility or localization is in scope, provide:

1. Target level (e.g. WCAG 2.2 AA) and any legal/organisational requirements.
2. Keyboard and assistive-technology expectations for critical journeys.
3. RTL / language strategy (including digit and date policy for Persian).
4. List of components and flows that need explicit bidirectional testing.
5. Testing scope actually planned or completed, with limitations.
6. Residual risks.

### 9. Acceptance criteria

Accessibility and localization work meets minimum professional standard when:

- [ ] Critical journeys are operable by keyboard with visible focus.
- [ ] Interactive controls have accessible names and appropriate roles.
- [ ] Forms associate labels and errors correctly.
- [ ] Contrast targets are met for text and meaningful UI.
- [ ] `prefers-reduced-motion` is respected.
- [ ] `lang` and `dir` are correct; logical properties are used for layout.
- [ ] Key components have been checked in RTL where relevant.
- [ ] Automated + basic manual checks are recorded with scope and limitations.
- [ ] No claim of full compliance is made beyond the evidence.

If major journeys remain untested with keyboard or in RTL, report them as **Not verified**.

## Part B - WCAG 2.2 quick reference

Persian/RTL specifics live in `domains/persian-rtl.md`. This file covers WCAG 2.2 practice and general i18n.

### Accessibility (WCAG 2.2 AA is the reference target)
- **Structure:** semantic HTML before ARIA; one `h1`; landmarks (`header/nav/main/footer`); lists for lists; tables only for tabular data with `th scope`.
- **Keyboard:** everything operable by keyboard; visible focus (WCAG 2.2: focus not obscured, 2.4.11); logical order; no keyboard traps; skip link; shortcuts can be disabled/remapped.
- **Names and states:** every control has an accessible name; icon-only buttons need `aria-label`; state via `aria-expanded/selected/pressed/current`, live updates via `aria-live` (polite) sparingly.
- **Forms:** visible `<label for>`, group related fields with `fieldset/legend`, errors associated with `aria-describedby` and announced, validate on blur/submit not on every keystroke, preserve input on error, `autocomplete` tokens, do not require re-entry of data already given (WCAG 2.2 3.3.7).
- **Target size:** at least 24x24 CSS px (2.5.8), 44x44 recommended on touch. Dragging needs a non-drag alternative (2.5.7).
- **Colour:** 4.5:1 body text, 3:1 large text and UI/graphics (use `scripts/contrast_check.py`); never colour alone for meaning (status, chart series, validation).
- **Motion and media:** honour `prefers-reduced-motion`; no auto-playing motion > 5 s without pause; captions/transcripts; no flashing > 3/s.
- **Reflow and zoom:** works at 320 CSS px wide and 200% zoom without two-dimensional scrolling (except data tables/maps with a scroll container).
- **Dialogs/menus:** focus moves in, is trapped appropriately, Esc closes, focus returns to the trigger; prefer native `<dialog>`/`popover` or proven primitives (Radix, React Aria, Base UI).
- **Authentication:** no cognitive-test-only login (3.3.8); allow paste in password fields.
- Automated tools (axe-core, Lighthouse) detect only part of the issues; **do not claim compliance without manual keyboard and screen-reader checks**, and name which were done.

### Localization (general)
Externalise strings; plurals and gender via ICU/`Intl.PluralRules`; no text in images; allow 30-40% expansion; locale-aware formatting through `Intl`; store data locale-neutral (ISO dates, canonical units) and format at the edge; test with real translated content, not lorem ipsum; set `lang` on foreign-language fragments.
