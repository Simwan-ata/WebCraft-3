# Ecosystem: components, motion, licensing, standards

Starting points only; always check the current official version before relying on details.

## Components and primitives
Candidates (options, not requirements): React Bits, Magic UI, Square UI, Radix UI, React Aria, Base UI, Storybook.

Purpose: reusable primitives, interaction patterns, and design-system development.

Guidance:
- Headless primitives (Radix UI, React Aria, Base UI) give accessible behaviour without imposing visuals; prefer them for complex widgets (dialog, menu, combobox).
- Collections of animated or styled components (React Bits, Magic UI, Square UI) speed up visuals but need review for accessibility, bundle size, licence, and framework fit.
- Storybook documents and tests components in isolation.
- Select only what the project needs; apply the source evaluation policy below.

## Motion and 3D tools
Candidates: GSAP, Motion for React, Rive, Lottie, Three.js, React Three Fiber.

Purpose: animation, timelines, interactive motion, immersive experiences.

| Tool | Strength | Watch for |
|---|---|---|
| CSS / WAAPI | No dependency, cheap | Limited orchestration |
| Motion for React | Declarative React animation, layout transitions | React-only |
| GSAP | Powerful timelines and scroll | Licence terms for your use case; verify on the official site |
| Rive | Interactive, state-machine vector animation | Runtime size, authoring tool |
| Lottie | Designer-authored playback | File size, limited interactivity |
| Three.js / R3F | Real 3D | GPU cost, accessibility, fallback |

Always plan reduced-motion and fallback behaviour (`domains/ui-ux-interaction-motion.md`).

## Source evaluation and licensing policy
## Source evaluation policy
Before recommending any library, verify and report:
1. Official repository or website.
2. Current maintenance status (recent releases, open issues).
3. Documentation quality.
4. Licence.
5. Framework compatibility and version support.
6. Transitive dependencies.
7. Security considerations (advisories, supply-chain risk).
8. Bundle size and performance impact.
9. Accessibility.
10. Commercial-use restrictions.

If you cannot verify an item (no browsing, no package access), say it is unverified instead of guessing.

## Rules
- Do not assume all assets and examples in a repository share its source-code licence (fonts, images, models, icons often differ).
- Do not recommend every available library; fewer dependencies mean less risk.
- Popularity is not a security assessment.
- Pin versions and record the licence in the handover document.

## Standards and learning sources
Use these as starting points; always check the current official version before relying on details.

## Design inspiration (visual and layout ideas only)
Awwwards, The FWA, SiteInspire, Land-book, Lapa Ninja, One Page Love.

## Product UX research (real flows and patterns)
Mobbin, Refero, Page Flows.

## Engineering references
Official React, Next.js, Vue, and Svelte documentation; MDN Web Docs; web.dev; Vercel engineering resources.

## Accessibility
WCAG 2.2, WAI-ARIA Authoring Practices, axe-core.

## Testing
Playwright, Storybook, Lighthouse, axe-core.

## Security
OWASP Top 10, OWASP ASVS, official framework security documentation.

## Performance
Core Web Vitals, Lighthouse, Chrome DevTools, web.dev.

Policy: inspiration sites inform direction; they are not sources of copyable assets. Do not reproduce another site's protected design, text, or imagery.
