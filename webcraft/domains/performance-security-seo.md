# Performance, Security and SEO

These three concerns are design and architecture constraints, not late optimisation passes. Treat them as acceptance criteria from the first meaningful decision.

## 1. Performance

### Targets
Use Google’s “good” thresholds at the 75th percentile as the default bar unless the product context justifies different numbers:

- **LCP** ≤ 2.5 s  
- **INP** ≤ 200 ms  
- **CLS** ≤ 0.1  

Lab tools (Lighthouse, WebPageTest) approximate. Field data (CrUX, RUM) decides real-user experience. Always state whether a number is lab or field and under what conditions.

### Budget before building
Define a budget early and treat violations as defects unless explicitly accepted with recorded risk.

Examples (adjust to context):
- Content / marketing site: ≤ 170–300 KB compressed JS on the critical path; ≤ 1 MB total first load on mobile.
- Application / dashboard: higher budgets are acceptable if heavy modules (charts, export, 3D) are lazy-loaded and primary interaction remains responsive.

### Levers in order of typical payoff
1. Ship less JavaScript (static, islands, server rendering where SEO or first paint matters).
2. Correct image strategy (modern formats, responsive `srcset`, explicit dimensions, lazy-load below the fold).
3. Fonts: self-host WOFF2, subset aggressively, `font-display: swap`, preload only the critical weight. Persian fonts are large — subset is mandatory.
4. Defer or remove third-party scripts that are not essential to the first interaction.
5. Cache hashed static assets for a long time; keep HTML short-cache or negotiated.
6. Reserve space for media and dynamic content to protect CLS.
7. Debounce, virtualise or paginate heavy lists; move expensive work off the main thread when necessary.

### Measurement rules
- Record the tool, device class, throttling and date.
- Distinguish “we measured X in the lab” from “field data shows Y”.
- Performance regressions on critical journeys are bugs.

For constrained or Iranian networks see `domains/delivery-offline.md`.

## 2. Security (frontend-relevant)

Primary references: OWASP Top 10 and relevant parts of ASVS. Frontend work cannot replace server-side enforcement.

### Non-negotiables
- **XSS / output encoding:** Never insert untrusted data with `innerHTML`. Prefer `textContent` or framework auto-escaping. Sanitize rich text with a vetted library. Prefer a strict CSP (`default-src 'self'`; avoid `unsafe-inline` where possible; use nonces or hashes).
- **AuthN / AuthZ:** Hiding a button is not security. Authorise every sensitive action on the server. Deny by default. Perform object-level checks (IDOR). Rate-limit and lock out sensibly. Session cookies: `HttpOnly; Secure; SameSite=Lax` or `Strict`.
- **Injection:** Parameterised queries / safe APIs only. Validate type, length and allow-lists server-side. Never build shell, SQL or HTML from raw input.
- **Sensitive data:** Classify data. Minimise collection. No secrets in client code, repositories or single-file tools. Logs must not contain personal, financial or national-ID data. Iranian national ID, phone numbers, financial figures and HR data are sensitive by default.
- **Supply chain:** Pin versions, review licences and advisories (`references/ecosystem.md`), prefer maintained packages, avoid install-time scripts from untrusted sources.
- **Client-only tools:** There is no real security boundary. State clearly that local-only tools protect data only as well as the user’s machine and browser profile.

### Headers worth setting
`Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy`, frame protection (`frame-ancestors` or equivalent), HSTS on HTTPS origins.

### Reporting
Separate “we implemented the control” from “we verified the control under test”. Record residual risks honestly.

## 3. SEO

SEO is largely a consequence of good information architecture, semantic HTML, performance and honest content.

### Foundations
- Semantic structure (`h1`–`h3`, landmarks, meaningful link text).
- Unique, descriptive `<title>` and meta description per important page.
- Canonical URLs where duplication is possible.
- Crawlable content: critical text should not depend on client-only rendering if SEO matters.
- Logical internal linking that reflects the information architecture.
- `robots.txt` and sitemap that match reality.
- Structured data only when it accurately describes the page; never fabricate.

### Rendering strategy impact
Prefer static or server-rendered HTML for content that must rank. Pure client-rendered SPAs need extra care (pre-rendering, hydration strategy, or acceptance that some content will be weaker for search).

### Measurement
- Distinguish technical readiness (indexable, fast, structured) from ranking outcomes (which depend on competition, links and query intent).
- Do not promise rankings.

## 4. Anti-patterns

- Claiming “the site is fast” from a single Lighthouse run on desktop.
- Client-side only authentication or authorisation checks.
- Shipping large client bundles for mostly-static content.
- Inventing structured data or meta content that does not match the page.
- Ignoring Persian font weight and subsetting costs.
- Treating security headers as optional decoration.

## 5. Deliverable expectations

When these topics are in scope, provide:

1. Performance budget and the measurement method (lab vs field).
2. Key security controls relevant to the surface area, with residual risks.
3. SEO foundations actually implemented (semantics, titles, crawlability, rendering choice).
4. Explicit statement of what was verified versus what remains untested.

## 6. Acceptance criteria

Work meets a professional baseline when:

- [ ] A performance budget exists and critical journeys have been measured or explicitly deferred with risk noted.
- [ ] Sensitive actions are described as server-authorised; client-only checks are not presented as security.
- [ ] No obvious XSS sinks or secret leakage in client code are left unaddressed.
- [ ] Important pages have semantic structure and sensible titles/descriptions.
- [ ] Rendering strategy matches SEO needs or the trade-off is recorded.
- [ ] Residual performance, security and SEO risks are stated rather than hidden.

If a claim cannot be backed by measurement or inspection, mark it **Not verified**.
