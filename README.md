![WebCraft Professional — Design with Intent. Engineer with Evidence.](assets/webcraft-banner.svg)

<p align="center">
  <strong>A professional AI skill for product strategy, UX, visual design and web engineering.</strong><br>
  From product vision to thoughtful, functional web experiences.
</p>

<p align="center">
  <a href="https://github.com/Simwan-ata/WebCraft-3/actions/workflows/validate-skill.yml"><img alt="Package validation" src="https://img.shields.io/github/actions/workflow/status/Simwan-ata/WebCraft-3/validate-skill.yml?branch=main&style=flat-square&label=package%20validation"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-2D6A62?style=flat-square"></a>
  <a href="https://github.com/Simwan-ata/WebCraft-3/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/Simwan-ata/WebCraft-3?style=flat-square&logo=github&label=stars"></a>
  <a href="https://github.com/Simwan-ata/WebCraft-3/network/members"><img alt="GitHub forks" src="https://img.shields.io/github/forks/Simwan-ata/WebCraft-3?style=flat-square&label=forks"></a>
  <a href="https://github.com/Simwan-ata/WebCraft-3/issues"><img alt="Issues" src="https://img.shields.io/github/issues/Simwan-ata/WebCraft-3?style=flat-square"></a>
  <a href="https://github.com/Simwan-ata/WebCraft-3"><img alt="Version 3.7.2" src="https://img.shields.io/badge/version-3.7.2-2D6A62?style=flat-square"></a>
</p>

<p align="center">
  <a href="webcraft/SKILL.md"><strong>Explore the skill</strong></a> ·
  <a href="docs/RELEASE-NOTES.md"><strong>Release notes</strong></a> ·
  <a href="CONTRIBUTING.md"><strong>Contribute</strong></a> ·
  <a href="mailto:alireza.taranejoo@gmail.com"><strong>Contact</strong></a>
</p>

---

## The idea

Most AI-assisted web workflows make it easy to produce a page. WebCraft focuses on the harder work: understanding the product, making deliberate design decisions, engineering real behaviour, and being precise about what has—and has not—been verified.

**WebCraft brings multiple professional disciplines into one modular, adaptive skill for AI assistants.**

It supports the lifecycle from discovery and research through information architecture, creative direction, design systems, frontend/backend architecture, implementation guidance, testing and quality review.

> **Not a hosted website builder.** WebCraft is an installable skill and instruction framework. It does not independently host websites, execute browser automation, or guarantee that every assistant environment can perform every integration.

## What makes it different

| Principle | What it means in practice |
|---|---|
| **Product before pixels** | Understand users, tasks, constraints and outcomes before choosing a visual style. |
| **Human-directed design** | Create context-specific visual systems rather than defaulting to repetitive AI aesthetics. |
| **Engineering before simulation** | A visible control is not considered a feature until its behaviour is implemented and tested. |
| **Evidence over claims** | Separate verified results, observations, assumptions and untested areas. |
| **Adaptive expertise** | Adjust guidance to the task and the user's level without limiting professional control. |
| **Governed change** | Use explicit scope, traceability and verification for consequential project changes. |

## From idea to delivery

`DISCOVER` → `RESEARCH` → `DESIGN` → `ARCHITECT` → `BUILD` → `VERIFY`

- **Product strategy & UX research** — problem framing, audiences, user needs and critical journeys.
- **Information architecture** — content models, navigation, task flows and structure.
- **Creative & visual direction** — art direction, composition, typography, colour and responsive behaviour.
- **Interaction & design systems** — states, feedback, motion, tokens, components and accessibility.
- **Web engineering** — frontend architecture, backend/data concerns, integrations and maintainability.
- **Quality & assurance** — accessibility, performance, security, SEO, functional tests and honest reporting.

## Quick start

1. Open the **[`webcraft/` skill source](webcraft/)**.
2. Start with the skill entry point: **[`webcraft/SKILL.md`](webcraft/SKILL.md)**.
3. Install the skill using the method supported by your AI assistant.
4. Give it a concrete task or project brief. For example:

   > Audit this website. Inspect the actual source, identify the most important UX and engineering risks, and propose a scoped change plan before modifying anything.

Installation conventions differ between assistant platforms; consult the documentation for your environment.

## Repository map

```text
webcraft/
├── SKILL.md                 # Skill entry point and routing
├── core/                    # Core operating principles and protocols
├── domains/                 # Specialist design and engineering disciplines
├── archetypes/              # Product-specific guidance
├── workflows/               # Build, audit/redesign and release workflows
├── references/              # Standards and ecosystem references
├── templates/               # Reusable project deliverables
├── evaluation/              # Quality and release criteria
└── scripts/                 # Package and project verification tools

assets/                      # Brand and design assets
docs/                        # Release and usage documentation
.github/workflows/           # Continuous integration
```

The downloadable skill package is available as **[`webcraft (1).skill`](webcraft%20%281%29.skill)**. The source directory is also browsable directly in this repository.

## Validation and release honesty

GitHub Actions checks the distributable package archive and runs its structural validator. The current package inspection reports **0 structural errors and 1 warning** (the core `SKILL.md` exceeds the validator's recommended size).

These checks are useful safeguards, not a certification. They do **not** establish assistant-runtime behaviour, generated website functionality, browser interactions, accessibility conformance, security, performance or deployment. Behavioural conversation tests have not been reported as run for this release.

See the [3.7.2 release notes](docs/RELEASE-NOTES.md) and [release acceptance criteria](webcraft/evaluation/release-acceptance.md).

## Contribute

Issues, evaluations, documentation improvements and focused pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Changes to core operating principles, truthfulness or verification rules require particular care.

## Author, contact and licence

Created and maintained by **Alireza Taranejoo** · [GitHub profile](https://github.com/Simwan-ata)

If you need guidance, implementation help, or have questions about using WebCraft, contact the creator:

**[alireza.taranejoo@gmail.com](mailto:alireza.taranejoo@gmail.com)**

Released under the [MIT License](LICENSE). Third-party libraries, fonts, assets, examples and trademarks remain subject to their own licences and terms.

---

### If WebCraft is useful to your work

Consider **starring the repository** so you can find it again and help other developers discover it. If you try it, feedback through Issues is valuable: real use cases and reproducible findings help the project improve.

<p align="center">
  <a href="https://github.com/Simwan-ata/WebCraft-3/stargazers"><strong>Star WebCraft on GitHub</strong></a>
</p>
