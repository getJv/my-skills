# My skills

A curated collection of skills for the owner's AI agents. This repository started from [Fabio Akita's my-skills](https://github.com/akitaonrails/my-skills) and is being adapted to the owner's workflows. Individual skills may retain their original assumptions, attribution, and licenses until reviewed and adapted.

## Curation

The [review index](docs/index-review.md) records each skill's status and a pinned source link. The [2026-12-17 review](docs/review-2026-12-17.md) covers the initial collection, the [pstack review](docs/review-pstack-2026-12-17.md) records the analysis of nine additional skills, and the [2026-12-20 review](docs/review-2026-12-20.md) records four later pstack imports.

- **Keep** means the owner selected the skill for the collection. Some still have planned improvements.
- **Quarantine** means further study or adaptation is needed. Quarantined skills are kept under [`quarantine/`](quarantine/), outside the active top-level skill directories. Do not install or activate them until they are reviewed and moved back.
- **Removed** means the owner decided against retaining the skill. Keep its index entry and do not restore or re-review it automatically during upstream comparisons.
- **Rejected** means the owner reviewed an upstream skill and chose not to import it. Keep its index entry and do not import or re-review it automatically during upstream comparisons.
- **Pending review** means a newly discovered upstream skill has not yet been evaluated or imported.

When comparing upstream changes, use the index to identify new skills and preserve existing decisions. Record new review outcomes and source links in the index, and document significant decisions in a dated review. Do not copy upstream updates into the collection without reviewing them.

## Layout

Active skills have top-level directories containing a `SKILL.md` and any supporting files. Quarantined skills retain their files under `quarantine/` for future review. Moving a skill does not disable existing copies, symlinks, or agent configurations, and tools that scan recursively may still discover it. Check each local or remote agent's configured search paths when setting up the collection.

The `humanizer` package is vendored from [blader/humanizer](https://github.com/blader/humanizer) at version 5.0.0, without its Git metadata. Review upstream changes before updating the package.
