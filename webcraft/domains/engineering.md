# Engineering: frontend, backend and data

Parts: A decisions, APIs, data, auth, operations (quick reference) - B frontend engineering standards - C backend and data architecture standards. Delivery limits: `domains/delivery-offline.md`; security/performance: `domains/performance-security-seo.md`.

## Part A - Decisions, APIs, data, auth, operations

Contents: 1 Decide with reasons - 2 Frontend - 3 Backend and APIs - 4 Data - 5 Auth - 6 Operations - 7 Quality gates. Delivery limits (offline, single-file, restricted networks): `domains/delivery-offline.md`. Security/performance detail: `domains/performance-security-seo.md`. ADR format: `templates/architecture-decision-record.md` or `templates/documents.md`.

### 1. Decide with reasons
For each material choice (framework, rendering, state, data store, hosting, library) record context, constraints, at least two real options, criteria, recommendation, trade-offs, risks and how to validate (`core/operating-principles.md`). Weight team skill, hosting, SEO needs, interactivity and budget; never choose by popularity. Start simple: a modular monolith or static site beats premature services.

### 2. Frontend
| Situation | Default | Why |
|---|---|---|
| Content/marketing, SEO matters | Astro, or SvelteKit/Next/Nuxt with static or server rendering | Least JS, indexable HTML |
| Authenticated app, rich interaction | SPA or hybrid (React/Vue/Svelte) | State-heavy, SEO irrelevant |
| Internal tool, no server, limited network | Single-file HTML + vanilla JS/Preact | Zero infrastructure (`domains/delivery-offline.md`) |
| Dashboards | Library by data volume and RTL support; canvas > ~5k points, SVG otherwise | Accessibility, export |
| Forms-heavy | Native validation + schema validator; server re-validates | Never trust the client |

**Rendering:** SSG (content that changes rarely), SSR (personalised/SEO-critical), ISR/revalidation (large catalogues), islands (mostly static with pockets of interactivity), SPA (behind login). **State:** local first; lift only when shared; server-cache library for remote data (stale-while-revalidate); global store only for truly global state; URL as state for shareable views. **Routing:** file-based when the framework provides it; hash-based for single-file tools. **Errors:** boundaries per route, visible recovery, no silent catch. **Types:** TypeScript or JSDoc at module boundaries; validate all external data (JSON import, API) at runtime. **Components:** small, composable, accessible primitives; one source of truth for tokens (`domains/visual-design-systems.md`). **Libraries:** justify each (`references/ecosystem.md`); for Persian/RTL verify RTL provider, Jalali date picker and chart RTL support before adopting.

### 3. Backend and APIs (when the product stores or processes data)
- **Contract first:** define resources, request/response shapes, error format and versioning before UI work; OpenAPI is a good artefact. Machine-readable errors (e.g. RFC 9457 "problem details"): stable `type`, human `title`, per-field errors.
- **REST basics:** nouns for resources, correct methods and status codes, idempotent PUT/DELETE, **idempotency keys for non-idempotent POSTs that move money or create orders**, pagination (cursor for large/changing sets, offset only for small stable ones), filtering/sorting whitelists, rate limiting, request size limits, timeouts.
- **Validation:** client for UX, server for truth; schema-validate every payload; reject unknown fields where safe.
- **Integrations:** treat every external call as failing: timeouts, retries with backoff, circuit breaking, idempotency, webhooks verified and replay-safe; keep secrets server-side.
- **Background work:** queue anything slow or retryable (email/SMS, exports, imports, reports); make jobs idempotent; surface status to the user.
- **Files:** validate type/size, store outside the web root or in object storage, scan if risk warrants, never trust file names.

### 4. Data
- Start from the domain: entities, relationships, ownership, lifecycle (create, change, archive, delete). For multi-module platforms map bounded contexts and data ownership first, screens second.
- Relational by default for transactional data; choose document/key-value/search stores for a stated reason. Normalise until it hurts, denormalise deliberately.
- Use real constraints (PK/FK/unique/check) - the database is the last line of integrity. Money as integer minor units or decimal, never float; canonical units (Rial vs Toman: `domains/persian-rtl.md`); timestamps in UTC/ISO, dates as dates.
- Migrations versioned, reversible where possible, tested on a copy; soft delete + audit trail where accountability matters; retention and privacy rules defined (what is kept, why, for how long).
- Multi-tenancy: pick one isolation model (row-level with tenant id enforced centrally, schema-per-tenant, or database-per-tenant) and enforce it at the data layer, not only in the UI.

### 5. Authentication and authorisation
- First-party web apps: server-side sessions with `HttpOnly; Secure; SameSite` cookies are usually simpler and safer than hand-rolled JWT handling; use OAuth2/OIDC for third-party identity; never roll your own crypto; hash passwords with a modern algorithm (Argon2id/bcrypt/scrypt).
- Authorisation is enforced **on the server, per action and per object** (RBAC for roles; add attribute/ownership checks to prevent IDOR). Hiding a button is not security. Deny by default; log denials.
- MFA and recovery flows are part of the design, not an afterthought; rate-limit and monitor login.

### 6. Operations
Environments (dev/stage/prod) with separate secrets; configuration via environment, never in the repo; CI: lint, types, tests, build, dependency audit; observability: structured logs (no personal/financial data), metrics, error tracking, health checks, alerts on user-visible failure; backups with **tested** restore; rollback plan for releases; documented runbook in the handover (`workflows/release.md`).

### 7. Quality gates
Typed/validated boundaries, tests at the right level (many unit/logic tests, fewer integration tests, few end-to-end flows), accessibility and RTL checks (`domains/testing-quality.md`), no feature that exists only visually, dependencies justified and licences recorded, repository readable by another engineer (clear structure, README with run/test/build steps, ADRs for material decisions).

## Part B - Frontend engineering standards

Decide architecture and implementation with explicit reasons tied to product constraints, team reality, performance budget, SEO needs, accessibility requirements, and long-term maintainability. Never choose a technology because it is popular.

### 1. Decision framework (mandatory order)

Evaluate in this sequence. Stop and recommend when a clear fit emerges; do not continue to more complex options without justification.

1. **Content & SEO criticality**  
   Mostly static or marketing content + strong SEO → prefer static/SSR/SSG (Astro, Next.js App Router with static, Nuxt, SvelteKit, 11ty, plain HTML + light JS).

2. **Interactivity level**  
   - Low (forms, light toggles, one or two interactive islands) → vanilla JS or progressive enhancement is often best.  
   - Medium (dashboard filters, multi-step forms, real-time updates) → modern framework with careful state boundaries.  
   - High (complex client state, offline, collaborative) → full SPA or hybrid with clear server authority.

3. **Team & operational reality**  
   Existing fluency, deployment constraints, hiring market, and ability to maintain the stack for 2+ years outweigh theoretical purity.

4. **Performance budget**  
   Define early: LCP, INP, CLS targets and JavaScript weight limits. A framework that forces large client bundles for a content site is a defect.

5. **Security & data sensitivity**  
   Auth, personal data, or financial flows require server-side enforcement. Client-only checks are not security.

### 2. Framework selection guidance

| Situation | Prefer | Avoid / Caution |
|-----------|--------|-----------------|
| Content site, blog, marketing, docs | Astro, Next.js (static), Nuxt, SvelteKit, 11ty | Heavy SPA frameworks |
| Authenticated app / dashboard | Next.js, Nuxt, SvelteKit, Remix, or solid React/Vue SPA | Pure static generators |
| Highly interactive but SEO still matters | Hybrid (SSR + islands or selective hydration) | Full client-only SPA |
| Simple landing or brochure | Vanilla HTML/CSS/JS or Astro with zero/near-zero JS | React/Vue “just in case” |
| Team already strong in one ecosystem | Stay in that ecosystem unless constraints force change | Switching for novelty |
| Extreme performance / low-end devices | Astro islands, Qwik, solid vanilla, or carefully tuned Svelte | Large React/Vue apps without code-splitting discipline |

**Rule:** Write the reason for the chosen stack in one or two sentences and record the rejected alternatives with why they were rejected. Popularity is not a reason.

### 3. Architecture principles

- **Server is the source of truth** for data that matters (auth, permissions, prices, inventory, user records). Client state is a cache or UI concern.
- **Components should be small and composable.** Prefer composition over deep inheritance or giant “god” components.
- **State locality:** Keep state as close as possible to where it is used. Lift only when multiple siblings genuinely need it.
- **Boundaries:** Typed or validated contracts at API and component boundaries. Do not trust raw external data.
- **Progressive enhancement:** Core user journeys should work with JavaScript disabled or delayed whenever the product type allows it.
- **Error surfaces:** Every async operation and form must have explicit loading, success, and error UI states. Silent failures are defects.
- **No visual-only features:** A control that looks interactive but has no implemented behaviour is a bug, not a “nice-to-have”.

### 4. Rendering strategy

Choose deliberately:

- **SSG / Static** — best for content that changes infrequently. Fastest, cheapest, most cacheable.
- **SSR** — good when content is personalised or must be fresh at request time while still needing SEO.
- **ISR / on-demand revalidation** — useful middle ground for content sites with occasional updates.
- **CSR / SPA** — acceptable for highly interactive authenticated tools where SEO of the app shell is irrelevant.
- **Islands / partial hydration** — preferred when only small parts of a mostly-static page need interactivity.

Document the chosen strategy and the pages or routes that deviate from it.

### 5. State, data fetching and forms

- Prefer server-fetched data (loader functions, RSC, `getServerSideProps`-style patterns, or API routes) over client-side fetching for initial render when SEO or performance matters.
- Client fetching is appropriate for subsequent interactions, infinite scroll, or purely private data.
- Forms: use progressive enhancement where possible. Validate on the server. Show field-level and form-level errors clearly. Disable submit while pending. Preserve user input on error.
- Avoid global client stores (Redux-style) unless the application genuinely has complex cross-cutting client state. Most apps need far less.

### 6. Performance rules

- Set a JavaScript budget early (e.g. < 150–200 kB compressed for critical path on content sites).
- Measure LCP, INP, CLS. Treat regressions as bugs.
- Lazy-load non-critical components and routes.
- Prefer CSS for simple interactions over JavaScript when possible.
- Images: correct size, modern formats, explicit dimensions, lazy loading below the fold.
- Fonts: subset, `font-display: swap` or optional, avoid invisible text.
- For Persian/Arabic: choose fonts with proper glyph coverage and digits; test line-height and word-breaking.

### 7. Accessibility & internationalisation (non-negotiable)

- Semantic HTML first. ARIA only when native elements are insufficient.
- Full keyboard support and visible focus states.
- Honour `prefers-reduced-motion`.
- Real RTL support using logical properties (`margin-inline`, `padding-inline`, `inset-inline`, etc.), not mirrored LTR hacks.
- Language and `dir` attributes correctly set. Mixed LTR/RTL content handled safely.
- Forms and errors associated with labels and announcements.

### 8. Testing expectations

Minimum viable quality bar for any non-trivial frontend:

- Static / type checks pass.
- Critical user journeys covered by end-to-end or integration tests (Playwright, Cypress, or equivalent).
- Component behaviour tested where logic is non-trivial.
- Accessibility checks (axe-core or equivalent) on key pages.
- Manual keyboard and screen-reader smoke test on primary flows.

Record what was actually run, what passed, what failed, and what was not run. Never claim “fully tested” without evidence.

### 9. Anti-patterns (reject by default)

- Choosing React/Next/Vue “because everyone uses it” with no constraint analysis.
- Shipping a large client bundle for a mostly-static marketing site.
- Client-side only authentication or authorization checks.
- Giant components that fetch, transform, and render everything.
- Global state for data that could stay local or server-owned.
- Ignoring loading and error states.
- Decorative motion that ignores `prefers-reduced-motion`.
- Hard-coded LTR styles that break in RTL.
- Invented metrics, testimonials, or dashboard numbers in demos.
- “It looks fine in my browser” as the only quality evidence.

### 10. Deliverable checklist

When recommending or implementing a frontend solution, always produce:

1. **Chosen stack + one-sentence rationale** and rejected alternatives.
2. **Rendering strategy** per major route type.
3. **State & data ownership** summary (what lives on server vs client).
4. **Performance budget** and key risks.
5. **Accessibility & RTL notes** specific to the project.
6. **Testing plan** with what will be verified and what remains out of scope.
7. **Concrete starting structure** (folder layout or key component sketch) so the user can accept or adjust immediately.

### 11. Acceptance criteria for frontend work

A frontend delivery is not complete until:

- [ ] Primary user journeys function end-to-end (not just visually).
- [ ] Loading, empty, error and success states are implemented for async operations.
- [ ] Keyboard and basic screen-reader paths work on critical flows.
- [ ] RTL (if required) is architecturally correct, not a late patch.
- [ ] Performance budget is measured or explicitly deferred with recorded risk.
- [ ] No feature exists only as a non-functional visual control.
- [ ] Evidence of checks (commands, test output, or documented manual verification) is available.

If any item is incomplete, report it as **Not verified** or **Partial** rather than implying completion.

## Part C - Backend and data architecture standards

When the product stores, processes or authorises data, backend and data decisions are first-class design work. UI that hides a control is not security. Client-side checks are not truth.

### 1. When this domain applies

Load this module when the work involves any of:

- Persistent user or business data
- Authentication or authorisation
- Server-processed forms, payments, or workflows
- Integrations with external systems
- Multi-user or multi-tenant behaviour
- Audit, retention or privacy obligations

For pure static marketing sites with no server state, keep backend scope minimal and say so explicitly.

### 2. Decision sequence

1. **Domain model** — entities, relationships, ownership, bounded contexts  
2. **Trust boundaries** — what the client may claim vs what the server must enforce  
3. **AuthN / AuthZ model** — identities, sessions/tokens, roles, object-level rules  
4. **API contracts** — resources, commands, errors, versioning  
5. **Persistence** — storage choice, schema, transactions, migrations  
6. **Integrations** — external services, failure modes, idempotency  
7. **Operations** — logging, monitoring, backup, recovery, deploy/rollback  
8. **Privacy & retention** — data classes, retention, deletion, minimisation  

Record material decisions with rationale and rejected alternatives (`core/operating-principles.md`, `templates/documents.md`).

### 3. Domain model and data ownership

- Name entities in user/business language, not only table names.
- Define relationships and cardinality; mark authoritative sources of truth.
- For multi-module products: map bounded contexts and which context owns each data type.
- Prefer clear ownership over shared mutable tables without an owner.
- Document lifecycle: create → change → archive → delete (and who can trigger each step).

### 4. Authentication and authorisation

- **Authentication** establishes identity (session, token, SSO, etc.).
- **Authorisation** is enforced on the **server** for every sensitive action. Deny by default.
- Perform **object-level** checks (IDOR-safe): “can *this* user act on *this* resource?”
- Role checks alone are insufficient when resources are user-scoped or tenant-scoped.
- Session/cookie guidance: `HttpOnly`, `Secure`, sensible `SameSite`; token storage risks stated honestly.
- Rate-limit authentication and sensitive endpoints; define lockout/backoff behaviour.
- Client UI may hide unavailable actions for UX; it must never be the only control.

### 5. API contracts

For each endpoint or message:

- Purpose and auth requirements  
- Request shape and validation rules  
- Success response  
- Error model (machine-readable code + safe human message)  
- Idempotency expectations (especially for POST/PATCH that create side effects)  
- Versioning policy (URL, header, or content negotiation)  

Prefer predictable error shapes. Never leak stack traces, internal IDs, or sensitive fields to unauthorised clients.

### 6. Validation and trust

- Client validation improves UX only.
- Server validation is mandatory for truth: type, length, range, format, allow-lists, business rules.
- Re-validate everything at the trust boundary; do not trust hidden form fields, client-calculated prices, or role claims from the client.

### 7. Persistence, transactions and concurrency

- Choose storage for access patterns and consistency needs, not fashion.
- Define transaction boundaries for multi-step writes that must succeed or fail together.
- Handle concurrency explicitly where lost updates matter (optimistic versioning, locking, or conflict APIs).
- Migrations are part of the design: forward-safe changes, rollback strategy, and compatibility with running app versions.
- Avoid unbounded queries; paginate or cursor large collections by default.

### 8. Idempotency and retries

- Network retries happen. Design create/update operations so duplicate requests do not corrupt state.
- Use idempotency keys for payment-like or provisioning operations.
- Make external side effects (email, SMS, webhooks) safe under at-least-once delivery where possible, or record delivery state.

### 9. External services and integrations

- Treat third parties as unreliable: timeouts, partial failure, duplicate callbacks.
- Isolate integration adapters; do not scatter vendor-specific calls through domain logic.
- Record what is synchronous vs asynchronous; define user-visible behaviour when the dependency is down.
- Secrets stay in server-side configuration or a secret manager — never in client code or repos.

### 10. Multi-tenancy (when relevant)

- Choose isolation model (row-level tenant key, schema-per-tenant, DB-per-tenant) with explicit trade-offs.
- Every query and authorisation check must be tenant-scoped by default.
- Prevent cross-tenant data leakage in search, exports, logs and support tools.
- Document admin/break-glass access separately.

### 11. Logging, monitoring and audit

- Log security-relevant events (auth failures, permission denials, admin actions, data exports).
- Never log secrets, raw passwords, full payment data, or unnecessary personal data.
- Define what operators need to diagnose production issues (correlation IDs, key business identifiers).
- Health checks and basic metrics (latency, error rate) for critical endpoints.

### 12. Backup, recovery and rollback

- Backup frequency and retention aligned with acceptable data loss (RPO).
- Recovery procedure tested or explicitly marked **Not verified**.
- Application rollback: how to revert a bad deploy without stranding migrations.
- For destructive admin operations, prefer soft-delete or recoverable workflows where the domain allows.

### 13. Privacy, retention and compliance posture

- Classify data (public, internal, personal, sensitive). Iranian national ID, phone numbers, financial and HR data are sensitive by default in this skill’s context.
- Collect the minimum needed; document retention and deletion paths.
- Encrypt in transit (TLS); encrypt at rest where appropriate to the threat model.
- Know who can access production data and under what process.

### 14. Deploy and release interaction with ASES

- Backend changes that alter behaviour, data shape or trust boundaries are typically **T2** or higher under ASES.
- Pair schema migrations with application version compatibility notes.
- Release notes should list data migrations, required config, and rollback steps.
- Do not claim “deployed” without evidence of the actual release path used.

### 15. Anti-patterns

- Authorisation only in the UI  
- Trusting client-supplied prices, roles or tenant IDs  
- Secrets in frontend bundles or git history  
- Fire-and-forget writes with no idempotency under retry  
- Migrations that cannot roll back and were never tested on a copy of production-like data  
- Logging entire request bodies that contain personal data  
- Shared database with no owner and no bounded context  
- “We’ll add multi-tenancy later” without a tenant key strategy  

### 16. Deliverable expectations

When backend/data work is in scope, provide:

1. Entity/relationship summary and ownership  
2. AuthN/AuthZ rules (including object-level)  
3. API contract sketch for critical operations  
4. Persistence and migration approach  
5. Idempotency and failure behaviour for critical writes  
6. Logging/audit and privacy notes  
7. Residual risks and what is **Not verified**

### 17. Acceptance criteria

Backend/data design is ready for implementation when:

- [ ] Server-side authorisation is defined for every sensitive action  
- [ ] Validation responsibilities are explicit (client UX vs server truth)  
- [ ] Critical write paths have a stated consistency/idempotency approach  
- [ ] Data lifecycle (including delete/archive) is not left implicit  
- [ ] External dependencies have timeout and failure behaviour  
- [ ] Secrets and sensitive log data are addressed  
- [ ] Migration and rollback intent is stated  
- [ ] Unverified operational claims (backup restore, load test, penetration test) are labelled **Not verified**

If the UI is ahead of the server contracts and auth rules, mark the feature as **not implementation-complete** regardless of visual polish.
