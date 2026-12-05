# Delivery: restricted networks, offline and single-file tools

Part A: constraints of restricted/unstable networks, intranets and self-hosted assets (applies to any product whose users may lack open internet). Part B: single-file HTML and local-first tools (dashboards, calculators, planners, report generators). Reference implementation: `assets/starter-dashboard-fa.html`. Persian/RTL: `domains/persian-rtl.md`.

# Part A - Network, hosting, offline, intranet
Applies whenever the product will run for users in Iran, inside a corporate intranet, or in any restricted/unstable network. Availability of external services varies by time, ISP and organisation: **treat every third-party runtime dependency as a risk to be justified, and say what was and was not verified.**

## A1. Default stance: self-contained
- **No runtime dependency on external CDNs** (font CDNs, jsDelivr, cdnjs, unpkg, Google Fonts, external icon fonts, remote images, analytics, chat widgets, reCAPTCHA-style services) unless the user confirms they are reachable for the actual audience.
- **Self-host fonts** (WOFF2, subset, `font-display: swap`), icons (inline SVG or sprite), libraries (vendored, pinned, licence file kept). Record each vendored asset's name, version, licence and source URL in the handover document.
- **Single-file option:** for tools shipped as one HTML file, inline CSS/JS and embed subset fonts as base64; state the size cost (base64 adds ~33%) and keep under a sensible budget (<1.5 MB preferred; justify more).
- Provide a **graceful no-network mode**: every feature either works offline or says clearly that it needs the network.

## A2. Build and dependencies
- `npm`/`pip` registry access may need a mirror or an offline cache: ask where the build will run; commit lockfiles; avoid postinstall scripts and packages that download binaries at install time.
- Prefer dependency-light stacks (vanilla JS, Preact, Svelte, Astro static) for intranet tools; avoid build chains that need live network at runtime.
- Choose libraries whose licences allow the planned (possibly commercial) use; check font and icon licences separately from code licences (`references/ecosystem.md`).

## A3. Hosting and data
- Ask early: public internet, intranet, or standalone files on user machines? Who administers it? Is HTTPS available? Are there data-residency or classification rules?
- **Do not send corporate or personal data to external SaaS, AI or analytics endpoints from the product without explicit approval.** Local-first processing is the default for sensitive business data (financials, HR, strategy, personal IDs).
- Provide backup/restore (export/import JSON) for local-first tools; browser storage can be cleared (`domains/delivery-offline.md`).
- Maps, geocoding, payment, SMS/OTP, e-signature: choose providers by actual availability and legal fit for the target users; mark integrations "not verified" until tested from the target network. Never fabricate API shapes or endpoints.

## A4. Performance on constrained links
- Budgets: first load under ~300 KB compressed JS for content sites; lazy-load heavy modules (charts, XLSX parsing, 3D); compress (Brotli/gzip); cache aggressively with hashed filenames.
- Avoid large hero videos/WebGL for audiences on slow or metered mobile networks unless essential; provide a static fallback.
- Test throttled (e.g. "Slow 3G"/"Fast 3G" profile) and with the CDN domains blocked to prove the page still works.

## A5. Locale defaults
- Persian UI, Jalali calendar, Saturday week start, Rial/Toman labelling - see `domains/persian-rtl.md`. Provide English/LTR where the audience includes partners abroad: design the language switch as a first-class feature, not a mirrored copy.

## A6. Evidence to report
State: which external hosts the final build contacts (list from the network panel or from a source scan), which assets are vendored, which features were tested offline, and what was not tested from the target network.

# Part B - Single-file HTML tools and local-first apps
For dashboards, calculators, planners, report generators and internal tools delivered as one `.html` file (or a small folder) that runs in the browser with no server.

## B1. Architecture checklist
- **State model first:** one in-memory state object, pure functions to derive views, a `render()` that rebuilds from state. Avoid reading truth back from the DOM.
- **Schema versioning:** every saved/exported document carries `{ "app": "<name>", "schemaVersion": N, ... }` plus a `migrate(doc)` chain. Reject unknown/newer versions with a clear message.
- **Persistence ladder:** in-memory -> IndexedDB (preferred for >5 MB or structured data) -> localStorage (small settings only) -> explicit **Export/Import JSON** (mandatory for anything the user cannot afford to lose). Wrap every storage call in try/catch and render correctly when storage is unavailable or empty (private mode, cleared data, sandboxed iframes).
- **Sandbox facts to check before relying on storage:** `localStorage`/`sessionStorage` are **not available** in claude.ai chat artifacts; published artifact pages allow them per-artifact with limits; `file://` pages behave per-browser (Chrome/Edge/Firefox differ on storage and `fetch` of local files). State which environment you verified.
- **Autosave:** debounce (300-800 ms), show "saved at hh:mm" status, warn on `beforeunload` only when there are unsaved changes.
- **Undo/redo** for destructive actions on user data, or a confirm dialog with a clear description plus a restore path.
- **Large data:** parse in chunks or a Web Worker; virtualise tables above ~1,000 rows; paginate before you virtualise if accessibility matters.

## B2. Import
- Accept CSV/XLSX/JSON with explicit validation: required columns, types, row-level error report (row number + reason), duplicate handling, and a preview before commit.
- CSV: detect delimiter (`,` `;` `\t`), strip BOM, handle quoted newlines. Persian data: run `normalizeFa` on text, `toLatinDigits` on numeric cells, parse dates via `parseJalaliString`/ISO, keep original raw value in an audit column when needed.
- XLSX parsing needs a library (e.g. SheetJS/xlsx or ExcelJS): vendor it, pin the version, check licence and known advisories; do not rely on a CDN.
- Never `eval`, never `innerHTML` imported text; use `textContent` or sanitise with a vetted sanitizer.

## B3. Export
- CSV: UTF-8 **with BOM** for Excel + formula-injection guard (`toCSV` in `assets/persian-utils.js`).
- Print/PDF: author `@media print` (hide chrome, break rules `break-inside: avoid`, `@page` size/margins, RTL preserved) and rely on browser print-to-PDF; test the actual print preview.
- Download via `Blob` + `URL.createObjectURL` + revoke; in sandboxed/published pages downloads may be blocked - check and provide a fallback (copy to clipboard / open in new tab).

## B4. Quality bar
- Every visible control is wired to working logic or labelled non-functional (`scripts/dead_ui_scan.py`).
- All numbers on screen trace to a defined formula; keep a visible "calculation notes" panel or tooltip for non-obvious metrics; **test calculations against a hand-computed sample** and record the sample in the handover.
- Empty, loading, error and "too much data" states exist for each data view.
- Keyboard operable; focus visible; works at 360 px and in print.
- No remote requests unless declared (`domains/delivery-offline.md`); verify by listing hosts in the source.
- Security: escape all data inserted into HTML, validate all imported JSON, no secrets in the file, set a restrictive CSP `<meta http-equiv="Content-Security-Policy">` where hosting allows (`default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; font-src data:` is a workable starting point for a fully inlined file; loosen only with reason).

## B5. Structure that scales (when one file exceeds ~1,500 lines)
Keep one deliverable file but organise internally with clear banner comments: `/* ===== CONFIG ===== */ /* ===== STATE ===== */ /* ===== DOMAIN LOGIC (pure) ===== */ /* ===== STORAGE ===== */ /* ===== VIEW ===== */ /* ===== EVENTS ===== */ /* ===== INIT ===== */`. Domain logic must be testable without the DOM; provide a small self-test function runnable from the console that asserts key calculations.
