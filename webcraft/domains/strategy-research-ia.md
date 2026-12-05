# Strategy, research and information architecture

Parts: A quick reference and decision tables - B product strategy standards - C UX research standards - D information architecture standards. Read A first; load B-D sections as the task needs depth. Templates: `templates/documents.md`.

## Part A - Quick reference and decision tables

Use for: goals and scope, who the users are, what evidence exists, how content and navigation are organised. Output templates: `templates/documents.md` (Product Brief). Next step after this module: `domains/ui-ux-interaction-motion.md`.

### 1. Product strategy (state each in 1-2 sentences, in this order)
1. **Problem:** whose problem, how painful, how handled today.
2. **Value proposition:** why this product, why now, why us.
3. **Audiences:** primary vs secondary; for each, the *job to be done*: "When [situation], I want to [motivation], so I can [outcome]".
4. **Business objectives with measures:** baseline -> target -> how measured -> by when. A goal without a measurement method is a wish.
5. **Critical journeys:** the 3-5 tasks that must work (everything else is secondary).
6. **Scope, exclusions, constraints:** budget, time, platform, languages, legal/privacy, integrations, hosting/network (`domains/delivery-offline.md`).
7. **Success and acceptance criteria.**

Prioritising scope: MoSCoW (must/should/could/won't) for the release; ICE or impact-effort-confidence scoring for ranking options. Always state what is deliberately *not* included and what each cut trades off.

Metrics: pick few, tie each to a decision. HEART (Happiness, Engagement, Adoption, Retention, Task success) is a useful checklist; for web products task success rate and time-on-task are usually the most honest. Separate leading indicators (activation, task completion) from lagging ones (revenue, retention). Do not invent baselines.

Pitfalls: stakeholder preference mistaken for validated need; unmeasurable goals; scope growth without trade-offs; solution-first briefs ("we need a dashboard") without the decision it supports.

### 2. UX research
Choose by the question:

| Question | Method | Typical size / note |
|---|---|---|
| What do users need, why? | Interviews, contextual inquiry | ~5-8 per segment, stop when themes repeat |
| Can they complete the task? | Moderated/unmoderated usability test | ~5 per distinct user group finds most major problems (heuristic, not a guarantee); repeat after fixes |
| How much / how often? | Analytics, surveys | Surveys need enough responses for the segments you compare; state the margin |
| How should content be grouped? | Card sorting (open/closed) | Larger samples than interviews (often 15+) |
| Can they find it? | Tree test, first-click test | Needs more participants than usability tests; quantitative |
| What does the market do? | Competitive/pattern audit | Label as inspiration, not proof of what works |
| What is already wrong? | Heuristic evaluation (Nielsen's 10), support-ticket and analytics review | Fast, cheap; combine two reviewers |

Low-budget path when no research exists: stakeholder interviews, support tickets, analytics, competitive audit, 3-5 informal tests with real users. Record: research question, method, sample, evidence, limitations, implications.
Rules: ask about past behaviour, not hypotheticals; avoid leading questions; separate observation from interpretation; **never fabricate participants, findings, statistics or quotes**; if no evidence exists, present clearly labelled hypotheses with a validation plan.

### 3. Information architecture
**Deliverables:** content inventory (URL/owner/type/audience/status/keep-merge-kill) - classification scheme - sitemap - navigation model (primary, secondary, utility, footer, in-page) - user and task flows - page-type content hierarchy - search/filter model - role-aware structure (what each role can reach) - URL scheme - multilingual structure.

**Method:** inventory -> group by users' mental model (card sort if possible) -> label in users' words -> design navigation -> test findability of top tasks (tree test or scripted walkthrough).

**Navigation patterns**

| Pattern | Fits | Watch for |
|---|---|---|
| Top bar, 5-7 items | Marketing, corporate, content sites | Mega-menus hide structure on mobile and hurt keyboard use; keep them shallow |
| Left sidebar | Apps with many sections | Collapsed state, icon-only labels, role-based items |
| Tabs | Peer views of one object | Not for sequential steps or for more than ~6 |
| Hub-and-spoke | Task-focused flows, mobile | Needs a clear way back |
| Search-first | Large catalogues, docs | Needs good empty/zero-result states and synonyms |
| Wizard/stepper | Long, ordered tasks | Show progress, allow back, save state |

**Rules:** organise around user tasks and vocabulary, not the org chart; primary content within ~3 levels; every page has one clear place in the hierarchy; consistent labels (one name per concept); breadcrumbs for deep hierarchies; important tasks reachable from every entry point; URLs readable and stable (Persian slugs: choose UTF-8 or transliteration once, keep it); multilingual sites need page-level language switching to the equivalent page, `hreflang`, and parity rules for untranslated pages.
**Findability test:** give 5 users 5 top tasks; success = reached the right page first try without backtracking. Record failures as IA defects.

### 4. Outputs for this stage
Product Brief, research summary (or hypotheses + validation plan), sitemap, 3-5 journey sketches, content inventory. Always show a short concrete sitemap or journey and one example of how a key task will be discovered.

## Part B - Product strategy standards

Product strategy answers why the product should exist, who it is for, what success looks like, and what is deliberately left out. It precedes visual design and feature lists.

Work in the order below. Keep each item short and evidence-based or clearly labelled as an assumption. Use `templates/documents.md` as the living record.

### 1. Sequence of decisions

1. **Vision and problem statement**  
   Whose problem is it, how painful is it, and how is it handled today?

2. **Value proposition**  
   Why this product, why now, and what makes it different from current alternatives (including “do nothing”)?

3. **Audiences**  
   Primary users who must succeed, secondary users/stakeholders, and explicit non-audiences.

4. **Outcomes**  
   User outcomes (observable results for the people who use it) and organisation/business objectives.

5. **Critical user journeys**  
   The 3–7 tasks that must work well. Everything else is secondary until these are solid.

6. **Scope and exclusions**  
   What is in for this version, what is explicitly out, and what is only a future candidate.

7. **Constraints**  
   Platform, language/direction, performance, accessibility, legal/compliance, integrations, timeline, team skills.

8. **Success and acceptance criteria**  
   How you will know the product is working; high-level conditions that must be true for release.

### 2. Evidence and assumptions

- Prefer evidence (research, analytics, support data, sales conversations, observed behaviour) over opinion.
- When evidence is missing, write **Assumption:** and note the impact if the assumption is wrong.
- Stakeholder preference is not the same as validated user need. Record both, and distinguish them.
- Do not invent personas, quotes, market sizes or testimonials.

### 3. Critical journeys

For each critical journey capture at least:

| Journey | User goal | Entry points | Success looks like | Main risks |
|---------|-----------|--------------|--------------------|------------|
|         |           |              |                    |            |

These journeys drive information architecture, interaction design, content priority and test focus. If a journey is not on this list, it should not dominate the first release.

### 4. Scope discipline

- Unstated scope becomes uncontrolled scope.
- Exclusions are as important as inclusions.
- Every new request should be checked against the critical journeys and the explicit exclusions.
- Use ASES scope tiers (T0–T3) so small safe changes are not forced through heavyweight ceremony, while high-impact changes remain controlled.

### 5. Success measures

Good measures are:
- Linked to user or business outcomes, not vanity metrics.
- Observable within a reasonable time.
- Hard to game accidentally.

Examples of weak measures: “number of features shipped”, “page views” without context, purely internal opinions of “polish”.

### 6. Anti-patterns

- Jumping to UI or technology choices before the problem and audience are clear.
- Treating the loudest stakeholder as the primary user.
- Goals that cannot be measured or falsified.
- Scope that only grows; never trades off.
- Product briefs that are never updated after discovery or usability findings.
- Claiming product-market fit or “users want X” without evidence.

### 8. Deliverable expectations

A usable product-strategy contribution includes:

1. Problem and value proposition in plain language.
2. Primary audience and non-audience.
3. Critical journeys table.
4. Clear in-scope / out-of-scope list for the current version.
5. Constraints that affect design and engineering choices.
6. Success measures and high-level acceptance criteria.
7. Open assumptions and the plan (even if lightweight) to reduce the riskiest ones.

### 9. Acceptance criteria

Product strategy is ready to guide design and build when:

- [ ] Problem, audience and value are stated without relying on undefined jargon.
- [ ] Critical journeys are explicit and few enough to focus the work.
- [ ] Scope and exclusions are written down.
- [ ] Assumptions are labelled and the highest-risk ones are visible.
- [ ] Success criteria are specific enough to be checked later.
- [ ] The brief can be handed to another professional who was not in the conversation and still understood.

If the team still disagrees on who the primary user is or what “done” means, the strategy work is **not finished**.

## Part C - UX research standards

Research exists to reduce uncertainty about users, their goals, contexts and the problems worth solving. It is not decoration for a design presentation.

Never fabricate participants, quotations, statistics, personas or findings. If real research has not been done, label statements as hypotheses or assumptions and state how they could be validated.

### 1. When to use which method

| Research question | Preferred methods | Typical output |
|-------------------|-------------------|----------------|
| What problems do people actually have? | Interviews, contextual inquiry, support analysis, diary studies | Problem statements, jobs-to-be-done, pain points |
| How do people currently solve this? | Contextual inquiry, journey mapping, analytics, competitive review | Current workflows, workarounds, opportunity areas |
| Can people use this design successfully? | Usability testing (moderated or unmoderated), tree testing, first-click tests | Task success, time, errors, satisfaction, findings |
| How many / how often / where do they drop off? | Analytics, surveys, funnel analysis, A/B tests | Quantitative patterns and magnitudes |
| What language and categories make sense? | Card sorting, tree testing, search-log analysis | Labelling and structure recommendations |
| What do comparable products do? | Competitive / comparative analysis | Pattern library, gaps, risks of copying |

Choose the lightest method that can answer the current decision. Do not run a large study when a few targeted interviews or a usability test of the critical flow would suffice.

### 2. Core process

1. **Frame the decision**  
   What design or product decision will this research inform? If the answer is unclear, research is likely to be wasted.

2. **Write precise questions**  
   Prefer questions that can be answered with evidence over vague “learn about users” goals.

3. **Select methods and sample**  
   Match method to question. Record who was (or will be) included and important exclusions.

4. **Collect and analyse**  
   Separate observation from interpretation. Keep raw notes or recordings when possible.

5. **Synthesise with traceability**  
   Findings should point back to evidence. Implications should be explicit.

6. **State limitations**  
   Sample size, bias, context, recency and what remains unknown are mandatory parts of the report.

### 3. Evidence standards

For every material research claim record:

- Research question
- Method
- Sample / source (and its limitations)
- Key evidence (observation, quote, metric, behaviour)
- Confidence level
- Implication for the product
- What is still unknown

**Acceptable:**  
“In 6 moderated usability sessions with existing customers, 5 participants failed to locate the export action on the first attempt (sessions 2026-11). Hypothesis: the action is too deeply nested. Recommended: move export to the primary toolbar and re-test.”

**Unacceptable:**  
“Users want a cleaner interface and more personalisation.” (no method, no sample, no evidence)

### 4. Working with limited or no research

Most real projects start with incomplete knowledge. In that case:

- State the assumptions clearly and label them as assumptions.
- Use proxy data carefully (support tickets, analytics, sales conversations, competitor patterns) and note the proxy nature.
- Propose the smallest research that would de-risk the next major decision.
- Do not invent personas or journey maps that imply research which never occurred.

Lightweight outputs (assumption logs, hypothesis backlogs, prioritised research questions) are more honest and useful than polished but fictional research artefacts.

### 5. Usability testing minimum standard

When testing designs or prototypes:

- Define the critical tasks in advance.
- Distinguish success, partial success and failure.
- Note where users hesitate, make errors or form incorrect mental models.
- Capture severity (critical blocker vs minor irritation).
- Separate usability findings from personal preference comments.
- Report how many participants exhibited each issue; avoid over-generalising from one person.

A single round of testing with 5–8 participants on the highest-risk flows is usually more valuable than large surveys of preference.

### 6. Analytics and quantitative data

- Treat analytics as behaviour under specific conditions, not as pure truth about intent.
- Watch for sampling bias, bot traffic, and changes in tracking.
- Combine quantitative patterns with qualitative understanding before making large design changes.
- Never present correlation as proven causation without additional evidence.

### 7. Competitive and comparative analysis

- Focus on how other products solve the same user jobs, not on visual copying.
- Note both strengths and failures of competitors.
- Record the date of review; products change.
- Distinguish “common pattern” from “good pattern for our users and constraints”.

### 8. Anti-patterns

- Inventing quotes, statistics or personas.
- Running research after the design is already decided, solely to justify it.
- Treating a survey of internal stakeholders as user research.
- Over-generalising from a handful of interviews without noting limitations.
- Producing elaborate journey maps that are never used for decisions.
- Ignoring negative or contradictory findings.
- Claiming “users want X” when the evidence only shows “some participants said X in this context”.

### 9. Deliverable expectations

A research contribution should include:

1. Decision or question it informs.
2. Method and sample (or explicit statement that no primary research was done).
3. Key findings with evidence links or references.
4. Implications and recommended design or product actions.
5. Limitations and residual uncertainties.
6. Suggested next research if major risks remain.

### 10. Acceptance criteria

Research work is usable for decision-making when:

- [ ] The decision it supports is explicit.
- [ ] Methods and sources are stated.
- [ ] Findings are linked to evidence.
- [ ] Assumptions and limitations are clearly labelled.
- [ ] No fabricated participants, quotes or statistics appear.
- [ ] Implications are actionable or explicitly note that more research is required.

If evidence is weak, the output must say so rather than projecting false confidence.

## Part D - Information architecture standards

Organize content and navigation around user tasks, mental models and vocabulary — never around the internal organisation chart, department names or technical system structure.

Good information architecture makes the most important actions and content easy to find, understand and complete. Poor IA forces users to learn the organisation’s internal language or to hunt through unrelated groups.

### 1. Core deliverables

Produce only what the project actually needs. Typical artefacts:

- **Content inventory** — what exists (or will exist), its type, owner and current status.
- **Content model / classification** — types, attributes and relationships.
- **Sitemap or hierarchy** — primary structure of sections and pages.
- **Navigation model** — primary, secondary/utility, contextual, footer and in-page navigation.
- **User and task flows** — steps required to complete critical journeys, including decision points and error paths.
- **Page-level hierarchy** — what is primary, secondary and tertiary on each major template.
- **Search & filtering model** (when relevant) — what can be searched/filtered, facets, empty states and result behaviour.
- **Permission-aware structure** — what each role can see, reach and act upon.

Do not create artefacts that will never be used. Prefer living documents that stay aligned with the product over elaborate but abandoned maps.

### 2. Process (lightweight and risk-based)

1. **Inventory & audit**  
   List existing content and planned content. Note volume, ownership, quality and redundancy.

2. **Understand mental models**  
   Use available evidence: support tickets, search logs, analytics, interviews, card sorting, or competitor patterns. If evidence is thin, state assumptions clearly.

3. **Group and label**  
   Group by how users think about the work, not by internal teams. Use the language users actually use.

4. **Define hierarchy and navigation**  
   Keep primary navigation shallow (ideally ≤ 3 levels for core content). Make top tasks reachable from major entry points.

5. **Design critical flows**  
   Map the steps, decisions, error states and success states of the highest-value journeys.

6. **Validate findability**  
   At minimum, walk through critical tasks. Prefer tree testing or moderated findability checks when the cost of being wrong is high.

7. **Record decisions and open questions**  
   Note why major groupings were chosen and what remains unvalidated.

### 3. Principles

- **Task first.** Structure should optimise completion of the most important user jobs.
- **User language.** Labels must match the words users recognise. Internal jargon is a barrier.
- **Shallow where possible.** Deep hierarchies increase the chance of getting lost.
- **Consistent patterns.** Similar content types should behave and be found in similar ways.
- **Progressive disclosure.** Show what is needed now; reveal complexity only when required.
- **Multiple entry points.** Important content should often be reachable by navigation, search and contextual links.
- **Permission reality.** Never design a structure that assumes every user can see everything.
- **Change is normal.** IA must be maintainable as content and features grow.

### 4. Navigation design checklist

- Primary navigation contains only the highest-value destinations.
- Current location is always clear (wayfinding).
- Utility actions (account, settings, help, logout) are consistently placed.
- Footer and secondary navigation do not duplicate or contradict primary navigation without reason.
- Mobile navigation preserves the ability to complete top tasks without excessive drilling.
- Breadcrumbs or equivalent orientation aids exist when hierarchy depth or complexity warrants them.
- Search (when present) has a clear scope and useful empty/results states.

### 5. Task flow quality bar

For every critical journey document at least:

- Entry points
- Preconditions and permissions
- Main steps and decision points
- Success state
- Key error and recovery paths
- What the user must understand at each step

A flow that only shows the happy path is incomplete for high-risk or complex tasks.

### 6. Common anti-patterns

- Organising by company departments or internal system names.
- Primary navigation with more than 7–9 items without strong justification.
- Deep trees (4+ levels) for content that users need frequently.
- Duplicate or near-duplicate sections that confuse which path to take.
- Labels that are clever or branded but unclear.
- Hiding critical tasks behind generic “More” or “Resources” menus.
- Designing a single global structure that ignores major differences between user roles.
- Treating the sitemap as a one-time deliverable that is never revisited.

### 7. Special considerations

**RTL / Persian / multilingual**  
Navigation order, reading direction and label length change. Test that the structure still feels natural and that translated labels remain clear and concise. Avoid structures that rely on English-length assumptions.

**Dashboard and application IA**  
Often less about “pages” and more about tasks, objects and states. Prioritise object-centric or task-centric models over classic page hierarchies when appropriate.

**Content-heavy sites**  
Invest more in classification, search, filtering and related-content patterns. Navigation alone will not scale.

**Permission-sensitive products**  
IA must make forbidden actions invisible or clearly disabled according to policy, and must not leak the existence of restricted content inappropriately.

### 8. Evidence and validation

Record:

- What research or data informed the structure.
- Which critical tasks were walkthrough-tested or tree-tested.
- Known weak points or untested assumptions.
- Changes made after validation.

Do not claim the IA is “validated” or “user-centred” without describing the actual methods and their limitations.

### 9. Deliverable expectations

When proposing or revising information architecture, provide:

1. Short rationale tied to user tasks and evidence (or explicit assumptions).
2. Clear sitemap or structural diagram (textual outline is acceptable).
3. Navigation model summary.
4. Critical task flows with success and key error paths.
5. Open questions and recommended next validation steps.
6. Acceptance criteria for the proposed structure.

### 10. Acceptance criteria

An information architecture proposal is ready for implementation when:

- [ ] Primary structure is organised around user tasks and language.
- [ ] Critical journeys have explicit flows including main error paths.
- [ ] Navigation model is defined and consistent.
- [ ] Depth and labelling risks have been reviewed.
- [ ] Permission differences are acknowledged where relevant.
- [ ] Assumptions and untested areas are stated.
- [ ] Concrete next validation steps are proposed if evidence is still thin.

If major structural decisions rest only on internal preference, flag them as **Assumed** rather than proven.
