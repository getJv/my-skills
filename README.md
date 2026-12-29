# My skills

A curated collection of skills for the owner's AI agents. This repository started from [Fabio Akita's my-skills](https://github.com/akitaonrails/my-skills) and is being adapted to the owner's workflows. Individual skills may retain their original assumptions, attribution, and licenses until reviewed and adapted.

## Curation

The [review index](docs/index-review.md) records each skill's status and a pinned source link. The [2026-12-17 review](docs/review-2026-12-17.md) covers the initial collection, the [pstack review](docs/review-pstack-2026-12-17.md) records the analysis of nine additional skills, the [2026-12-20 review](docs/review-2026-12-20.md) records four later pstack imports, and the [2026-12-23 review](docs/review-2026-12-23.md) records the Playwright skill import.

- **Keep** means the owner selected the skill for the collection. Some still have planned improvements.
- **Quarantine** means further study or adaptation is needed. If needed, quarantined skills are kept under `quarantine/`, outside the active catalog. The previous four were resolved in the [catalog review](docs/review-catalog-2026-12-29.md). Do not install or activate them until they are reviewed and moved back.
- **Removed** means the owner decided against retaining the skill. Keep its index entry and do not restore or re-review it automatically during upstream comparisons.
- **Rejected** means the owner reviewed an upstream skill and chose not to import it. Keep its index entry and do not import or re-review it automatically during upstream comparisons.
- **Pending review** means a newly discovered upstream skill has not yet been evaluated or imported.

When comparing upstream changes, use the index to identify new skills and preserve existing decisions. Record new review outcomes and source links in the index, and document significant decisions in a dated review. Do not copy upstream updates into the collection without reviewing them.

## Maintaining the collection

Start with [agent instructions](AGENTS.md), [architecture](docs/architecture.md)
and [conventions](docs/conventions.md). Check [security policy](SECURITY.md)
and the [script access matrix](docs/script-registry.md) before running tools.
The [maintenance guide](scripts/README.md) explains validation and digest review.
Use `$skill-maintainer audit` for a collection review.

## Discover and install

Start with the [Skills Handbook](docs/skills-handbook.md) or invoke
`$skill-hub` to find a capability by intent. The catalog includes nine
domain bundles and a standalone Hub. A profile selects only active skills.
See [installation and migration](docs/installation.md) for runtime-specific
directories and instructions for existing loaders.

```sh
python3 -I scripts/install-skills.py --profile full --dest "$HOME/.agents/skills"
# After reviewing the preview:
python3 -I scripts/install-skills.py --profile full --dest "$HOME/.agents/skills" --apply
```

The installer links complete direct skill directories from a stable local
checkout, including references and assets. It never installs nested vendor
mirrors. The complete Humanizer package lives in `vendor/humanizer`, outside
native skill discovery. The writing bundle has its portable entrypoint.
Humanizer remains vendored from [blader/humanizer](https://github.com/blader/humanizer)
at version 5.0.0. Review upstream updates before adopting them.

## Bundles

- [core](bundle-core/README.md)
- [engineering](bundle-engineering/README.md)
- [testing](bundle-testing/README.md)
- [game-development](bundle-game-development/README.md)
- [github](bundle-github/README.md)
- [project-setup](bundle-project-setup/README.md)
- [writing](bundle-writing/README.md)
- [reflect](bundle-reflect/README.md)
- [agent-tooling](bundle-agent-tooling/README.md)

See [architecture](docs/architecture.md) for routing and [AGENTS.md](AGENTS.md)
for the required maintenance sequence.

## Documentation maintenance

- [`reflect-docs`](bundle-reflect/skills/reflect-docs/SKILL.md) checks an active session, an explicit Git revision range, or a pull request for evidence-backed documentation gaps. It proposes changes read-only and edits only specifically approved proposals through [`technical-writing`](bundle-writing/skills/technical-writing/SKILL.md). It uses [`docsmap`](bundle-reflect/skills/docsmap/SKILL.md) when available, and works through direct repository inspection otherwise.
- [`docsmap`](bundle-reflect/skills/docsmap/SKILL.md) maps meaningful documentation purposes, audiences, feature coverage, and related code so agents can find destinations and spot overlap. It does not replace the implementation maps in [`codemap`](bundle-engineering/skills/codemap/SKILL.md).
- [`reflect`](bundle-reflect/skills/reflect/SKILL.md) selects relevant reviews. [`reflect-learnings`](bundle-reflect/skills/reflect-learnings/SKILL.md) focuses on durable agent learnings. [`reflect-public-docs`](bundle-reflect/skills/reflect-public-docs/SKILL.md) maintains product guides and agent usage instructions. Release Please remains responsible for generated changelogs and release outputs.

Example requests:

- `$reflect-docs review this active development session in the current repository`
- `$reflect-docs review HEAD~5..HEAD`
- `$reflect-docs review PR #123 in this repository`
- `$docsmap map documentation for the authentication workflow`

Codex and Antigravity discover workspace skills under `.agents/skills/`. Place or link the selected skill directories there in the consuming workspace. Installing these links does not change other harness directories.

## Adding a skill

Choose its owning bundle, create the direct skill directory, update the bundle
manifest, capabilities.yaml and relevant profile/relationship metadata. Record
curation and provenance. Run the generation, verification and routing checks
in [AGENTS.md](AGENTS.md). Commit source and generated outputs together.

## Skill assessment

[`skill-analyzer`](bundle-agent-tooling/skills/skill-analyzer/SKILL.md) inventories and assesses candidate skills before adoption. It supports individual skills, bundles, and upstream comparisons. It treats candidate files as untrusted and prepares proposals without applying them.

Example requests:

- `$skill-analyzer assess ./candidate-skill for this collection` (individual; defaults to `propose`).
- `$skill-analyzer scan ./candidate-repository` (bundle; defaults to `scan`).
- `$skill-analyzer review upstream changes since the previously reviewed revision for ./candidate-repository` (upstream; defaults to `review`).

The `scan`, `review`, and `propose` modes can be explicitly selected. A scan is initial triage, not a complete security assessment. Configure preferred models and fallbacks in [`models.yaml`](bundle-agent-tooling/skills/skill-analyzer/config/models.yaml). The skill checks the active runtime's available models where supported, respects explicit overrides, and falls back to an authorized compatible model or sequential work when appropriate. Model availability and runtime confirmation must be reported separately.

For a local static inventory, run:

```sh
python3 bundle-agent-tooling/skills/skill-analyzer/scripts/inventory.py /path/to/candidate
python3 bundle-agent-tooling/skills/skill-analyzer/scripts/inventory.py /path/to/candidate --json
```

The inventory reports observations without executing candidate content; its limits and exit codes are documented in the [bundle review reference](bundle-agent-tooling/skills/skill-analyzer/references/bundle-review.md). Analyzer recommendations are distinct from the owner's curation decisions.
