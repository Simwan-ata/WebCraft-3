# Archetype catalog

Combine archetypes when a product spans types. Dashboards and BI: `archetypes/dashboard-bi.md`. For each type: what to establish, a concrete blueprint, metrics, pitfalls. Procedure: `workflows/build.md` (new), `workflows/audit-redesign.md` (existing).

## Landing / marketing
**Establish:** the one action; who the visitor is and what they believe; real proof; the objections that stop people.
**Blueprint:** hero (value proposition in the visitor's words + one primary CTA) -> proof (real logos, numbers, testimonials) -> how it works (3 steps) -> benefits as outcomes -> objection handling/FAQ -> pricing or next step -> final CTA. Test: a stranger can say what it is, who it is for and what to do within 5 seconds.
**Metrics:** CTA conversion, scroll to CTA, form completion, page speed (LCP). Define events before building.
**Pitfalls:** competing CTAs; invented testimonials or numbers (never fabricate); animation that delays the message; long forms; no measurement plan.

## Corporate / industrial / holding
**Establish:** audiences (investors, clients, partners, regulators, job seekers) and their top tasks; proof points; sub-brand model (monolithic, endorsed, branded house); languages/directions; content ownership.
**Blueprint:** about + leadership + governance; business lines/subsidiaries; projects with measurable facts; HSE/sustainability; investors (reports, calendar, contacts); news; careers; contact. Navigation by audience task, not org chart; each business line page uses one template.
**Metrics:** task completion for top journeys, report downloads, enquiry quality, update freshness.
**Pitfalls:** org-chart navigation; stock imagery and vague claims; heavy motion undermining seriousness; stale content with no owner; no RTL/LTR plan.

## SaaS / enterprise
**Establish:** roles and permissions matrix; top three daily workflows; data volumes; onboarding; multi-tenancy; audit needs.
**Blueprint:** marketing site separate from app; app shell (sidebar + top bar + account/switcher); tables with sort, filter, pagination, saved views, bulk actions, density; detail pages with activity/audit; settings (profile, team, billing, API/integrations); notifications; empty states that teach; role-aware navigation.
**Metrics:** activation (first value), task success/time, weekly active, support tickets per feature.
**Pitfalls:** screens before the domain model and permissions; UI-only permission checks; tables without empty/error/pagination states; ignoring tenant isolation and audit.

## Web application (non-SaaS, tools)
**Establish:** what data the user creates and where it lives; what must survive refresh/device change/crash; multi-step workflows and failure points; who else can see or edit.
**Blueprint:** explicit state model, persistence ladder, import/export/backup, validation and recovery, offline behaviour (`domains/delivery-offline.md`).
**Pitfalls:** state lost on refresh without warning; features that look present but are not wired; no backup path; missing validation.

## E-commerce
**Establish:** what is sold, to whom, volume, markets; payment/shipping providers actually available; discovery model; trust and policies.
**Blueprint:** category/search/filter -> product page (images, price incl. tax/shipping clarity, variants, stock, delivery estimate, reviews, policies) -> cart -> checkout (guest first, few steps, address/shipping/payment, order summary always visible) -> confirmation + tracking -> returns. Structured data (Product, Offer).
**Metrics:** conversion, add-to-cart rate, checkout drop-off by step, average order value, search success.
**Pitfalls:** custom payment handling instead of a certified provider; forced account creation; missing stock/error/out-of-region states; price/tax logic only on the client; slow image-heavy pages.

## Portfolio / creative
**Establish:** the impression and the next step (hire, commission, contact); the three projects that best prove the claim.
**Blueprint:** concise intro -> 3-6 case studies (context, role, problem, process, outcome, learning) -> about -> contact. Media optimised (responsive images, lazy loading, poster frames).
**Pitfalls:** originality that sacrifices navigation and legibility; heavy media with no performance plan; visuals with no thinking or outcome.

## Editorial / media
**Establish:** content model (article, series, author, topic); publishing workflow and tools; discovery; monetisation.
**Blueprint:** article template (measure 60-75 characters, leading 1.6-1.8, clear heading scale, pull quotes sparingly), topic/author archives, related content, search, newsletter, share/preview metadata, structured data (Article), RSS if relevant.
**Pitfalls:** poor type scale/line length; intrusive ads and overlays hurting reading and Core Web Vitals; weak taxonomy and internal links.

## Educational
**Establish:** who learns, at what level, with what goal; what mastery looks like and how it is assessed; where feedback happens; offline/low-bandwidth needs.
**Blueprint:** objective -> short content -> practice -> immediate feedback -> review/spaced repetition -> progress view; assessment with explained answers; captions/transcripts; progress stored per account or exportable.
**Pitfalls:** content without practice; gamification that does not support learning; progress saved on one device without telling the user.

## Immersive / 3D
**Establish:** what 3D communicates that 2D cannot; supported devices (mid-range phones included); fallback and reduced-motion versions; asset budgets.
**Blueprint:** progressive enhancement: real HTML content and navigation first, 3D as an enhancement; explicit payload budget (start with a few MB for the initial 3D payload and justify more), compressed models/textures (glTF with Draco/Meshopt, KTX2), lazy load, capability detection and fallback, pause when off-screen or on low battery. Technology: `domains/ui-ux-interaction-motion.md`, `references/ecosystem.md`.
**Pitfalls:** 3D as decoration with high GPU/battery cost; no fallback for no-WebGL/low-power/reduced-motion users; content and navigation trapped in the canvas (inaccessible to keyboard and screen readers); unoptimised assets.
