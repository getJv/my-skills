# Reflect

Install [Writing](../bundle-writing/README.md) alongside this bundle.
See the [installation guide](../README.md#install-the-bundles).
Selectors are prompt conventions. The [router](skills/reflect/SKILL.md)
defaults to proposals. Use `$reflect-learnings` for the former `$reflect` behavior.

## Routing smoke tests

Run these against a disposable checkout with known changes. Check the selected
instructions and proposed sections. Confirm the working tree is unchanged
until specific proposals have been approved.

| Prompt and fixture | Expected result |
| --- | --- |
| `$reflect` after a recurring build mistake | Learnings proposal with supporting evidence |
| `$reflect docs` after an internal architecture change | Project docs only |
| `$reflect public` after a new CLI flag | Consumer guide and agent usage coverage, excluding internal paths |
| `$reflect all --propose` with a mixed README | Three assessments, one owner per section, no writes |
| `$reflect PR #123` with no PR access | Report missing evidence, no session substitution |
| `$reflect public --apply` without approved items | Proposals only |
| `$reflect all --apply` with one approved section | Only that section changes, each applicable editorial stage runs once |

- [`reflect-learnings`](skills/reflect-learnings/SKILL.md)

- [`reflect-docs`](skills/reflect-docs/SKILL.md)

- [`reflect-public-docs`](skills/reflect-public-docs/SKILL.md)

- [`docsmap`](skills/docsmap/SKILL.md)
