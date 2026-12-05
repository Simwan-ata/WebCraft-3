# Build workflow (new products, websites, tools, dashboards)

Apply `core/quality-and-examples.md` at every step; show a usable draft at each material step; ask only when the answer changes the outcome (`core/interaction-engine.md`). Phases are gates, not ceremonies: scale them to the project and to the request class.

| Phase | Do | Output | Done when |
|---|---|---|---|
| WF-01 Discovery | Objectives, users, critical tasks, constraints, scope/exclusions, acceptance criteria (`domains/strategy-research-ia.md`) | Product Brief | Assumptions written; scope agreed |
| WF-02 Research | Questions -> methods -> evidence -> patterns -> limitations; label hypotheses | Research summary | No fabricated findings |
| WF-03 Information architecture | Inventory -> classify -> sitemap -> navigation -> journeys -> test discoverability | Sitemap + journey sketch | Top tasks findable |
| WF-04 Visual direction | Identity -> proportional reference research (`references/reference-intelligence.md`) -> compare directions -> recommend (`domains/visual-design-systems.md`) | Direction + one screen example | User accepts/adjusts |
| WF-05 Design | Requirements -> sitemap -> journeys -> page hierarchy -> responsive strategy -> tokens + one sample component -> interactions -> accessibility | Design Brief + key screens | Every screen has states and recovery |
| WF-06 Design system | Primitives -> semantic tokens -> components/states -> usage docs -> consistency audit | Tokens + 1-2 specified components | Tokens are the single source |
| WF-07 Interaction and motion | Purpose -> pattern -> state transitions -> technology -> performance -> reduced motion -> test | Interaction specs | Each has trigger -> states -> feedback -> recovery |
| WF-08 Implementation | Architecture and ADRs -> technology with reasons -> data/API contracts -> approved scope only (`domains/engineering.md`) | Working code | Every visible feature backed by logic or labelled non-functional |
| WF-09 Verification | Four quality dimensions and the verification ladder (`domains/testing-quality.md`) | Quality Report | Evidence recorded; not-run listed |
| WF-10 Handover | `workflows/release.md` | Handover document | Run/test/build steps work |

Gate: architecture before UI. Reference research is done by WebCraft proportionally; do not make the user curate references. Avoid generic AI defaults (anti-slop rules).

## Dashboards (WF-D)
1. Identify the decisions supported and who makes them. 2. Define each metric (card in `archetypes/dashboard-bi.md`). 3. Inspect the real data (columns, types, gaps, duplicates, outliers); state limitations. 4. Design hierarchy: summary -> comparison -> detail. 5. Choose charts by question. 6. Define filters, cross-filtering, drill-down, export. 7. Build from the reference implementation `assets/starter-dashboard-fa.html` when single-file/local-first. 8. **Reconcile every headline number** against an independent computation (table: source value, dashboard value, difference); run `scripts/dead_ui_scan.py` and operate every control; round-trip import/export; complete the RTL checklist in `domains/persian-rtl.md` when Persian. 9. Deliver a metric dictionary with the dashboard.
Rules: no chart without a question; labels, units and periods always visible; empty, loading, error and stale-data states.
