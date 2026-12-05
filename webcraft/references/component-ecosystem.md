# Component ecosystem

Candidates (options, not requirements): React Bits, Magic UI, Square UI, Radix UI, React Aria, Base UI, Storybook.

Purpose: reusable primitives, interaction patterns, and design-system development.

Guidance:
- Headless primitives (Radix UI, React Aria, Base UI) give accessible behaviour without imposing visuals; prefer them for complex widgets (dialog, menu, combobox).
- Collections of animated or styled components (React Bits, Magic UI, Square UI) speed up visuals but need review for accessibility, bundle size, licence, and framework fit.
- Storybook documents and tests components in isolation.
- Select only what the project needs; apply the source evaluation policy in `licensing-and-dependencies.md`.
