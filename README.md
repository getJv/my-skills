# My skills

A curated collection of skills for the owner's AI agents. This repository started from [Fabio Akita's my-skills](https://github.com/akitaonrails/my-skills) and is being adapted to the owner's workflows. Individual skills may retain their original assumptions, attribution, and licenses until reviewed and adapted.

## Curation

The [review index](docs/index-review.md) records each skill's status and a pinned source link. The [2026-12-17 review](docs/review-2026-12-17.md) covers the initial collection, the [pstack review](docs/review-pstack-2026-12-17.md) records the analysis of nine additional skills, the [2026-12-20 review](docs/review-2026-12-20.md) records four later pstack imports, and the [2026-12-23 review](docs/review-2026-12-23.md) records the Playwright skill import.

- **Keep** means the owner selected the skill for the collection. Some still have planned improvements.
- **Quarantine** means further study or adaptation is needed. Quarantined skills are kept under [`quarantine/`](quarantine/), outside the active top-level skill directories. Do not install or activate them until they are reviewed and moved back.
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

## Layout

Active skills live in standalone directories or in a bundle under `skills/<name>/`. Each skill has a `SKILL.md` and optional supporting files. Quarantined skills retain their files under `quarantine/` for future review. Moving a skill does not disable existing copies, symlinks, or agent configurations, and tools that scan recursively may still discover it. Check each local or remote agent's configured search paths when setting up the collection.

The `humanizer` package is vendored from [blader/humanizer](https://github.com/blader/humanizer) at version 5.0.0, without its Git metadata. Review upstream changes before updating the package.

## Bundle catalog

- [bundle-agent-tooling](bundle-agent-tooling/README.md)
- [bundle-e2e-tests](bundle-e2e-tests/README.md)
- [bundle-engineering](bundle-engineering/README.md)
- [bundle-github-review](bundle-github-review/README.md)
- [bundle-project-setup](bundle-project-setup/README.md)
- [bundle-reflect](bundle-reflect/README.md)
- [bundle-release-automation](bundle-release-automation/README.md)
- [bundle-writing](bundle-writing/README.md)

Run `python3 -I scripts/validate-catalog.py` with PyYAML installed to check
[catalog.yaml](catalog.yaml), direct skill names, dependency cycles, script coverage and SHA-256 digests.
Each bundle lists its direct children. A null entrypoint means you choose a
specialist directly. Optional dependencies add capabilities when installed.
Keep the vendored Humanizer mirror and quarantine outside discovery.

## Install the bundles

[Reflect](bundle-reflect/README.md) uses [Writing](bundle-writing/README.md).
Their bundle.yaml files describe this collection for maintainers. Runtimes
discover the individual skills. From the repository root, choose the skill
directory for your harness and link the direct children only. This example
installs all bundles. To install a subset, replace the glob with selected
bundle paths and include their dependencies.

```sh
dest="$HOME/.agents/skills"
mkdir -p "$dest"
for src in "$PWD"/bundle-*/skills/*; do
  [ -f "$src/SKILL.md" ] || continue
  target="$dest/${src##*/}"
  if [ -e "$target" ] || [ -L "$target" ]; then
    printf 'Inspect existing installation: %s\n' "$target"
    continue
  fi
  ln -s "$src" "$target"
done
```

For upgrades, inspect old links with `readlink`. Remove only confirmed obsolete
links to the former top-level directories and release-automation/skills/, then rerun the loop. Preserve local
copies and customizations. Repeat for other configured skill directories and
restart the harness. Update saved prompts that expect the old `$reflect`
behavior to use `$reflect-learnings`.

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

Add `bundle-<domain>/skills/<name>/SKILL.md`, match its frontmatter name
to the directory and register it in the bundle manifest. For a new bundle
also update catalog.yaml and the links above. Validate and repeat the install
step for your configured skill directories.

Harnesses read `SKILL.md` at startup, so restart a running agent to pick up a
newly added skill.

To install skills from a repository with [`npx skills add`](https://www.skills.sh/docs/cli),
repeat `--skill` for each skill you want from that source:

```sh
npx skills add vercel-labs/agent-skills \
  --skill frontend-design \
  --skill skill-creator
```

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
