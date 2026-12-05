# UI/UX, interaction and motion

Parts: A quick reference (layout, forms, states, widget keys, motion) - B UI/UX design standards - C interaction design standards. Visual styling: `domains/visual-design-systems.md`; accessibility: `domains/accessibility-localization.md`; RTL: `domains/persian-rtl.md`.

## Part A - Quick reference

Use for: screens, layouts, forms, states, feedback, interaction specs, animation. Visual styling lives in `domains/visual-design-systems.md`; accessibility details in `domains/accessibility-localization.md`; RTL in `domains/persian-rtl.md`.

### 1. Every screen answers four questions
What is the user's goal here? What is the primary action (one per view)? What can go wrong? How do they recover? Acceptance: no dead-end states, no unlabeled controls, no state that exists only as a mockup.

### 2. Layout and hierarchy
- Hierarchy comes from size, weight, contrast, position and space, in that order of reliability; test with the squint test (blur the screen: can you still see what matters?).
- Group by proximity first, borders second. Whitespace is structure, not waste.
- Grid: 12 columns (or fewer) with token-based gutters; content max-width 60-75 characters for reading, ~1120-1280 px for app containers.
- Breakpoints from content ("where does this layout break?"), not device lists; mobile-first unless the product is desktop-bound.
- Navigation adapts: top bar -> menu button; sidebar -> drawer/bottom bar; keep the same labels everywhere.
- Tables on small screens: keep as table with horizontal scroll and a sticky identifying column, or transform to cards when rows are few; never hide columns silently.
- Touch: targets >= 24x24 CSS px (WCAG 2.2 minimum), 44x44 preferred; spacing between targets; no hover-only functions.

### 3. Forms
- Labels above fields, visible always (placeholder is not a label); one column by default; group related fields; mark *optional* rather than starring everything.
- Right control: native `type`, `inputmode`, `autocomplete` tokens; selects only for 5+ fixed options; radio for 2-5 exclusive options; avoid custom date pickers unless needed (Persian/Jalali: `domains/persian-rtl.md`).
- Validation: on blur or submit, then live-correct after the first error; never wipe the user's input on error; focus the first error and link it with `aria-describedby`; message = what happened + how to fix ("رمز عبور باید حداقل ۸ نویسه باشد").
- Long forms: save progress, show steps, allow back; confirm destructive steps; prevent double submit; show a result state (success with next step).
- Don't ask for data you don't need or already have.

### 4. Feedback and system states
- Response time lenses: ~0.1 s feels instant; ~1 s keeps flow (show something); ~10 s needs progress and a way to cancel.
- Loading: skeletons for content shapes, inline spinners for actions, progress bars for known durations. **Optimistic UI** only with rollback and error messaging.
- **Empty states** explain what belongs here and offer the first action. **Error types** need different handling: validation, system, permission, not-found, offline/slow. Errors are persistent and specific; toasts are for low-stakes confirmations and must not vanish before they can be read (`role="status"`; errors `role="alert"`).
- Prefer **undo** over "are you sure?"; if confirming, name the object and consequence ("حذف پروژه ‹الف›؟ این کار قابل بازگشت نیست").
- Permission denied explains why and who can grant access.

### 5. Interaction specification (per non-trivial interaction)
Purpose - trigger - preconditions - initial state - state transitions - feedback - keyboard - touch - error handling - recovery - reduced motion - accessibility - acceptance criteria - test cases (`templates/documents.md`). Include a one-line story: trigger -> states -> feedback -> recovery.

**Composite widgets: use native elements or proven primitives (`<dialog>`, `<details>`, popover, Radix, React Aria, Base UI) rather than inventing behaviour.** Keyboard essentials (WAI-ARIA Authoring Practices):

| Widget | Keys |
|---|---|
| Dialog | Focus moves in; Tab cycles; Esc closes; focus returns to trigger |
| Menu / menu button | Enter/Space/Arrow opens; Arrows move; Esc closes; type-ahead optional |
| Tabs | Arrows move between tabs (swap in RTL); Home/End; panel is tabbable |
| Combobox | Arrows move options; Enter selects; Esc closes; announces count/selection |
| Accordion/disclosure | Enter/Space toggles; `aria-expanded` |

### 6. Motion
Purpose first: motion must show hierarchy, state change, continuity or narrative; otherwise remove it.
- Durations: 100-150 ms press/hover, 200-300 ms most transitions, 300-500 ms large entrances; exits shorter than entrances. Easing: ease-out for entering, ease-in for leaving, ease-in-out for moving. Stagger small and capped.
- Animate `transform` and `opacity`; avoid layout-triggering properties; use `will-change` sparingly; trigger scroll effects with `IntersectionObserver`; avoid scroll-jacking.
- `prefers-reduced-motion`: replace large movement with fades or nothing; never hide essential content behind an animation that can fail.
- Page/view transitions: the View Transitions API is useful where supported; check current browser support and keep a no-animation fallback.

| Need | Prefer |
|---|---|
| Hover, fade, simple transitions | CSS transitions/animations |
| Programmatic control, no dependency | Web Animations API |
| React layout/component animation | Motion for React |
| Complex timelines, scroll choreography | GSAP (verify licence terms for your use) |
| Interactive vector/state-machine | Rive |
| Designer-authored playback | Lottie |
| True 3D | Three.js / React Three Fiber (`archetypes/catalog.md`) |
Choose the lightest option that meets the requirement; budget for low-end mobile; test frame rate and bundle cost.

### 7. UX review lenses (use as questions, not rules)
Nielsen's heuristics (visibility of status, match with real world, user control, consistency, error prevention, recognition over recall, flexibility, minimalism, error recovery, help); Hick's law (fewer choices speed decisions); Fitts's law (big, near targets); cognitive load (chunk, defer, default). Prefer meaningful interaction that helps the task over decorative complexity.

## Part B - UI/UX design standards

Design every screen so that a user can answer four questions immediately:

1. What is my goal here?
2. What is the primary action?
3. What information do I need?
4. What happens if something goes wrong?

Visual polish without clear task support is incomplete work.

### 1. Screen-level responsibilities

For each major view or template define:

- **User goal** of the screen
- **Primary action** (and secondary actions)
- **Content priority** (what must be seen first, second, later)
- **Layout per breakpoint** (not just “mobile / tablet / desktop” labels)
- **Component inventory** used on the screen
- **All relevant states** (see below)
- **Entry and exit points**
- **Error and recovery paths**
- **Empty and loading behaviour**

A screen that only exists as a static mockup of the ideal state is not finished.

### 2. Required states

Design and specify these states wherever they apply:

| State | Purpose |
|-------|---------|
| Default | Resting appearance |
| Hover / Focus | Pointer and keyboard indication |
| Active / Pressed | Moment of activation |
| Disabled | Why the action is unavailable (explain when useful) |
| Loading | Async work in progress |
| Empty | No data yet + guidance on what to do |
| Partial / Skeleton | Content structure known but data still arriving |
| Success | Confirmation of completed action |
| Error | What failed and how to recover |
| Permission denied | Clear explanation and next step |
| Not found / Edge | Unexpected but possible conditions |

Missing states are a common source of implementation defects and poor experience.

### 3. Forms and data entry

- Labels should be visible at all times; placeholder text is not a substitute for labels.
- Group related fields and use a logical reading / tab order.
- Validate at the appropriate moment (not only on final submit, not on every keystroke for all fields).
- Error messages must be specific, adjacent to the problem, and programmatically associated.
- Preserve user input after validation failures.
- Protect against double submission.
- Required vs optional should be clear without relying on colour alone.
- For complex forms: progress indication, save-as-draft where valuable, and clear sectioning.

### 4. Responsive and adaptive behaviour

- Define breakpoints from content and layout needs, not from a fixed device list.
- Mobile-first is the default unless the product is demonstrably desktop-primary.
- Touch targets: minimum 24×24 CSS pixels (WCAG 2.2); 44×44 is a safer practical target for primary actions.
- Re-prioritise content on small screens; do not merely shrink the desktop layout.
- Navigation patterns may change across breakpoints but top tasks must remain possible.
- Test reading length, table behaviour and form usability on real small viewports.

### 5. Feedback and system status

Users should never wonder:

- Did my action register?
- Is the system working?
- Did it succeed or fail?
- What should I do next?

Provide immediate acknowledgement for direct actions, progress for longer operations, and clear success or failure outcomes. Prefer calm, specific language over generic or alarming copy unless the situation is genuinely critical.

### 6. Content and hierarchy

- One clear primary message or action per view whenever possible.
- Use typography, spacing and position — not only colour or weight — to establish hierarchy.
- Support scanning: short paragraphs, meaningful headings, lists where appropriate.
- Write interface text as part of design, not as a late addition. Microcopy affects usability.
- For Persian and other RTL languages: verify line length, line-height, font suitability and that hierarchy still holds when direction is reversed.

### 8. Anti-patterns

- Designing only the “happy path” ideal state.
- Placeholder-only form labels.
- Hover-only critical actions.
- Primary actions that compete visually with multiple other strong CTAs.
- Using colour as the only means of conveying state or meaning.
- Hiding important actions behind unclear icons without labels.
- Infinite scroll as the sole access method for content users may need to reference.
- Treating mobile as a shrunk desktop design.
- Shipping screens whose buttons or controls have no defined behaviour.

### 9. Deliverable expectations

When producing or reviewing UI/UX design work, include:

1. Screen purpose and primary user goal.
2. Content and action priority.
3. Key states (at least default, loading, empty, error, success where relevant).
4. Responsive behaviour notes.
5. Form and feedback behaviour.
6. Accessibility considerations specific to the screen.
7. Open questions or assumptions.
8. Acceptance criteria that can be tested.

Annotated wireframes, high-fidelity designs or structured text specifications are all acceptable if they cover the above.

### 10. Acceptance criteria

A screen or flow is ready for implementation when:

- [ ] User goal and primary action are explicit.
- [ ] Important states are defined (not only the ideal default).
- [ ] Form behaviour and error recovery are specified.
- [ ] Responsive priorities are clear.
- [ ] Keyboard and basic assistive access have been considered.
- [ ] No control is shown without defined behaviour.
- [ ] Acceptance criteria are observable.

If major states or recovery paths are still undefined, mark the design as **Incomplete** rather than implementation-ready.

## Part C - Interaction design standards

Every interactive element must have a defined purpose, clear behaviour, and appropriate feedback. A control that only looks interactive is a defect.

Interaction design specifies how the product responds to user input across states, devices, input methods and error conditions. It sits between visual design and engineering: it defines the behaviour that both must support.

### 1. Required specification for each meaningful interaction

Use or adapt `templates/documents.md`. At minimum capture:

| Element | Description |
|---------|-------------|
| **Purpose** | What user goal this interaction serves |
| **Trigger** | What initiates it (click, keyboard, swipe, voice, system event…) |
| **Preconditions** | Required state, permissions or data before it can run |
| **Initial state** | How it appears and behaves before activation |
| **State transitions** | Sequence of states and what causes each change |
| **Feedback** | Immediate, progress and completion signals |
| **Input methods** | Mouse/pointer, keyboard, touch, and other relevant modalities |
| **Error handling** | What can go wrong and how the user recovers |
| **Accessibility** | Focus management, announcements, roles, reduced-motion behaviour |
| **Acceptance criteria** | Observable conditions that prove it works |
| **Test notes** | How it should be verified |

Lightweight interactions (simple links, basic buttons) need less documentation. Complex widgets, multi-step flows, destructive actions and anything involving money or data mutation need full treatment.

### 2. Core principles

- **Feedback is mandatory.** Direct manipulation should acknowledge input within ~100 ms. Operations longer than ~1 s need progress indication. Completion and failure must be unambiguous.
- **State completeness.** Design default, hover/focus, active, disabled, loading, empty, success, error and permission-denied states where they apply.
- **Reversibility.** Prefer undo or confirmation for destructive or hard-to-reverse actions.
- **Predictability.** Similar controls should behave similarly. Do not invent novel interaction patterns without strong justification.
- **Input method parity.** Keyboard users must be able to complete critical tasks. Touch targets must be adequately sized. Focus order must be logical.
- **Purpose over decoration.** Motion and micro-interactions should clarify state, hierarchy or causality. Purely decorative motion that ignores `prefers-reduced-motion` is harmful.
- **Graceful degradation.** Core tasks should remain possible when JavaScript is slow, limited or unavailable, whenever the product type allows it.

### 3. Common interaction patterns — quality expectations

**Buttons & links**  
Clear affordance, distinct visited/unvisited treatment where useful, disabled state that explains why when relevant, loading state that prevents double submission.

**Forms**  
Labels permanently visible (avoid placeholder-only labels). Inline validation at the right moment. Errors associated with fields and summarised when helpful. Preserve user input on failure. Disable or protect submit while pending.

**Dialogs & modals**  
Focus trapped correctly, Escape closes (when appropriate), return focus to trigger on close, clear title and primary action, non-modal alternatives preferred when possible.

**Navigation & menus**  
Current location indicated. Keyboard operable (arrow keys, Home/End, Escape where expected). Touch-friendly. No hover-only critical actions.

**Tabs, accordions, disclosures**  
Follow established patterns (WAI-ARIA Authoring Practices). Only one tab panel visible at a time unless deliberately multi-select. State is programmatically exposed.

**Tables & data dense views**  
Sortable columns have clear indication. Row actions are reachable by keyboard. Empty and loading states exist. Horizontal scroll is handled without trapping focus.

**Drag and drop / complex gestures**  
Provide keyboard and button alternatives. Give clear drop-target feedback. Support reduced-motion preferences.

**Infinite scroll & pagination**  
Prefer pagination or “load more” when users need to reach specific items or when accessibility and SEO matter. Infinite scroll must not trap keyboard or screen-reader users.

### 4. Timing and motion

- Immediate feedback for direct actions.
- Progress indication for waits that users will notice.
- Skeleton or structured loading preferred over generic spinners when content structure is known.
- Respect `prefers-reduced-motion`: provide an equivalent experience with minimal or no motion.
- Avoid motion that causes loss of context or makes reading difficult.

### 5. Error and recovery design

- Detect errors as early as practical.
- Explain what went wrong in plain language.
- Tell the user how to fix it or what happens next.
- Keep as much user-entered data as possible.
- Distinguish validation errors, system errors and permission errors.
- For irreversible outcomes, require explicit confirmation.

Silent failure or generic “Something went wrong” without recovery guidance is a design defect.

### 6. Accessibility requirements (interaction level)

- All functionality available via keyboard.
- Visible focus indicator that meets contrast requirements.
- Focus order matches visual and logical order.
- Dynamic content changes are announced appropriately (live regions or equivalent).
- Custom widgets use correct roles, states and properties and follow expected keyboard behaviour.
- Touch targets meet minimum size guidelines.
- Time limits can be extended or turned off where required by WCAG.

For Persian and RTL interfaces: ensure focus movement, reading order and announcement order remain coherent when direction is reversed.

### 7. Anti-patterns

- Hover-only actions that have no keyboard or touch equivalent.
- Buttons that look active but do nothing.
- Modals that cannot be closed with the keyboard or that lose focus.
- Forms that clear all input on a single validation error.
- Status changes that occur without any feedback.
- Custom widgets that ignore standard keyboard conventions.
- Motion that cannot be disabled and harms users with vestibular sensitivity.
- Relying on colour alone to communicate state.
- Infinite scroll as the only way to reach content that users may need to reference or share.

### 9. Deliverable expectations

When designing or reviewing interactions, provide:

1. Purpose and user goal of the interaction.
2. State list and transition summary.
3. Feedback and timing decisions.
4. Keyboard, touch and accessibility notes.
5. Error and recovery behaviour.
6. Concrete acceptance criteria.
7. Open questions or assumptions.

For complex flows, a simple state diagram or step list is often more valuable than long prose.

### 10. Acceptance criteria for interaction design

An interaction is ready for implementation when:

- [ ] Purpose and success condition are clear.
- [ ] All relevant states are defined (including loading, error, empty, disabled).
- [ ] Feedback and timing are specified.
- [ ] Keyboard and basic assistive-technology behaviour are addressed.
- [ ] Error and recovery paths are described.
- [ ] Acceptance criteria are observable and testable.
- [ ] Reduced-motion and RTL implications have been considered where relevant.

If behaviour is still ambiguous, mark the interaction as **Not fully specified** rather than ready for build.
