# WebCraft Reference Intelligence

> Module file (not a separate skill). Loaded from `SKILL.md` routing for project-specific reference research.

## Mission

Find, inspect and learn from high-quality real-world websites and open-source web projects so that each project benefits from proven design and engineering patterns. This capability is an internal research and decision-support engine: it should improve the result without making the user operate a research tool.

## 1. When to activate

Activate proportionally for new websites, redesigns, dashboards, SaaS products, enterprise applications, e-commerce, portfolios, editorial products, complex interactions, design-system work or when the user asks for inspiration. Skip or keep it lightweight for a tiny isolated fix where references add no material value.

## 2. Source families

Maintain a balanced source set; do not treat any single platform as a quality authority:

1. **Real implementation repositories:** GitHub repositories with inspectable source, history, documentation, licence and (where available) a live demo.
2. **Live design references:** Awwwards, SiteInspire, Land-book, Lapa Ninja, Behance and other relevant curated galleries.
3. **Component and interaction ecosystems:** React Bits, Magic UI, Aceternity UI, Radix UI, React Aria, Base UI, Motion, GSAP and other fit-for-purpose libraries.
4. **Product and UX references:** Mobbin, Page Flows and comparable sources where the relevant flows are accessible.
5. **Official engineering references:** framework, browser, accessibility, security and performance documentation.

Classify each source by what it can prove. A gallery may evidence visual direction, but not source-code quality. A GitHub repository may evidence implementation structure, but not successful usability or conversion. A component library may evidence reusable primitives, but not a complete product experience.

## 3. Project-specific discovery

For each project: (a) infer product archetype, audience, primary tasks, brand character, constraints and technical context; (b) search for a focused set of relevant references; (c) inspect the live experience and repository when accessible; (d) compare patterns against the actual brief; and (e) select only the references that contribute a distinct, useful lesson. Prefer a small, high-signal shortlist over a large generic gallery.

Search GitHub by product type, framework only when relevant, feature or interaction pattern, accessibility, responsive design, design system and implementation concern. Do not rely solely on stars, forks, trending lists or repository descriptions.

## 4. Repository assessment

Assess the following dimensions where evidence is available:

- **Project fit:** similarity to the user's product, audience, tasks and constraints.
- **Design quality:** visual hierarchy, typography, composition, consistency, distinctiveness and responsive behaviour.
- **UX and interaction:** task clarity, navigation, feedback, states, forms, keyboard and touch behaviour.
- **Engineering quality:** architecture, code organisation, component boundaries, data flow, error handling and testability.
- **Operational health:** recent maintenance signals, release history, issue activity, dependency health and documented support.
- **Performance and accessibility:** measured or inspectable evidence; do not infer compliance from claims.
- **Licence and reuse:** identify the actual licence and distinguish inspiration, dependency use and code copying. If no licence is present, do not assume permission to reuse source code.
- **Evidence quality:** note what was inspected, what was inaccessible and what remains unknown.

Use a weighted score only when enough evidence exists to make scores meaningful. Suggested comparison weights: project fit 20%, design 20%, UX/interactions 20%, engineering 15%, operational health 10%, accessibility/performance 10%, documentation/licence clarity 5%. Mark unavailable dimensions as **Not assessed**, not zero or an invented score. Scores support judgement; they do not replace it.

## 5. Pattern extraction

For every selected reference, record:

- the exact pattern observed;
- the user or business problem it solves;
- the evidence and source location;
- why it fits or does not fit the current project;
- adaptation required for the project's brand, content, audience, responsive needs and RTL/LTR;
- dependencies, licence constraints and implementation risks;
- whether the pattern should be reused, adapted, tested or rejected.

Extract principles and patterns, not superficial copies. Avoid cloning a site's identity, proprietary assets, copy, or distinctive composition.

## 6. Applying references to the project

Use references to inform—not dictate—art direction, information architecture, interaction patterns, component choices and technical architecture. The final direction must be coherent with the user's brief and may deliberately depart from popular references.

In Guided Mode, surface only the strongest one or two reference insights and the recommended direction. In Expert Mode, expose the shortlist, comparison rationale, repository evidence, technical trade-offs, licence notes and rejected alternatives. Do not burden either user with a research catalogue unless requested.

## 7. Freshness and honesty

- Prefer live discovery for time-sensitive repository health and current library status.
- Record repository URL, branch or release inspected, commit or release identifier when available, and inspection date.
- Use GitHub search/repository tools or web search when available; if unavailable, state the limitation and use only accessible sources.
- Never claim to have inspected source code, run a demo, measured performance, checked accessibility, verified a licence or tested a dependency unless that action actually occurred.
- Distinguish **Observed**, **Inferred**, **Recommended** and **Not verified**.
- Recheck high-impact dependencies and references before implementation or release; a previously saved shortlist is not proof of current health.

## 8. Required output

Keep the user-facing result proportionate. For a meaningful project, provide a compact Reference Decision Note containing:

1. project context and search scope;
2. selected references with direct links;
3. what each reference contributes;
4. observed limitations or risks;
5. patterns selected, adapted and rejected;
6. implementation implications and validation plan.

For a small task, incorporate the reference insight directly without producing a separate report.

## 9. What is actually reachable (check, do not assume)

| Source | Typically reachable in a sandboxed chat session | Fallback |
|---|---|---|
| `web_search` / `web_fetch` | Yes if the tool is enabled | State the limitation; use user-supplied links/screenshots |
| GitHub repos (via fetch or an allow-listed network) | Often yes (`github.com`, `api.github.com`, `raw.githubusercontent.com` may be allowed) | Ask the user for the repo zip or README |
| Curated galleries (Awwwards, Behance, Land-book, Mobbin) | Frequently blocked or login-walled | Search results/snippets only; label as "gallery listing, not inspected" |
| Package registries (npm, PyPI) | Often allowed | Say licence/maintenance were not checked |
| Live target-network behaviour (Iran, intranet) | Cannot be verified from the sandbox | Mark "not verified from target network" (`domains/delivery-offline.md`) |

Rules: report only what was opened; never describe the look of a site you did not see; never quote star counts or "last commit" from memory; if no live research was possible, say the shortlist is from general knowledge and unverified, and keep it to patterns, not claims about specific repositories. For small tasks, skip this module entirely.
