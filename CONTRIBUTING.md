# Contributing to WebCraft

## Before proposing a change

1. Describe the user problem and expected outcome.
2. Identify affected modules and possible side effects.
3. Keep changes focused and preserve existing behaviour unless a change is intentional.
4. Do not add dependencies without explaining their purpose and licence.
5. Do not claim a test passed unless it was actually run.

## Skill package changes

- Keep `SKILL.md` concise; move specialist detail into the relevant module.
- Update internal references when files move.
- Update `CHANGELOG.md` for user-visible changes.
- Run `scripts/package_check.py` from the extracted `webcraft/` directory.
- Record checks that were not run.

## Pull requests

Include the problem, proposed solution, changed modules, compatibility considerations, verification performed and known risks.

## Contact

[alireza.taranejoo@gmail.com](mailto:alireza.taranejoo@gmail.com)
