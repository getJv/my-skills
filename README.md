# My Skills

Reusable skills for AI coding agents, curated and maintained by [Jhonatan Morais (getJv)](https://github.com/getJv) for software engineering, game development and documentation workflows.

A skill is a directory containing a `SKILL.md` file with instructions and, when needed, reference files, scripts or supporting assets. Bundles group skills by domain. Profiles select what to install for a particular kind of work.

The standalone [Skill Hub](skill-hub/SKILL.md) helps an agent choose skills without reading every instruction file.

[Quick start](#quick-start) · [Skill catalog](#skill-catalog) · [How discovery works](#how-discovery-works) · [Maintaining the collection](#maintaining-the-collection) · [License](#license) · [Acknowledgments](#acknowledgments)

## Quick start

You need Git, Python 3 and an agent that can discover local skill directories. Review the repository and keep its checkout in a stable location, since the installer creates symbolic links to that checkout.

1. Clone the repository and enter it.

   ```sh
   git clone https://github.com/getJv/my-skills.git
   cd my-skills
   ```

2. Preview the full profile. This example uses the shared `~/.agents/skills` directory.

   ```sh
   python3 -I scripts/install-skills.py --profile full --dest "$HOME/.agents/skills"
   ```

3. Review the proposed links, then apply them.

   ```sh
   python3 -I scripts/install-skills.py --profile full --dest "$HOME/.agents/skills" --apply
   ```

4. Start a fresh agent session, check its skill inventory and try this prompt.

   > Use skill-hub to recommend the skills for reviewing a TypeScript API change. Explain the selection without changing any files.

The Hub should recommend relevant skills and check whether the agent can access them. The exact selection depends on the request, the installed profile and the agent's capabilities.

See the [installation guide](docs/installation.md) for user and workspace directories for Codex, Gemini CLI, OpenCode, Claude Code, Antigravity and Hermes.

## Skill catalog

[The Skills Handbook](docs/skills-handbook.md) lists every active skill, when to use it, when to avoid it and expected access. Each bundle also has its own README.

| Bundle | What it covers | Skills |
| --- | --- | --- |
| [Core](bundle-core/README.md) | Requirements, planning and continuity across sessions | `sharpen`, `implementation-handoff`, `work-continuity` |
| [Engineering](bundle-engineering/README.md) | Code reviews, diagnosis, architecture, security, performance and verification | `engineering-review`, `codemap`, `simplify`, `security-audit`, `benchmark-checklist`, `typescript-best-practices`, `dependency-inspection`, `verification-planning` |
| [Testing](bundle-testing/README.md) | Browser journeys, reproducible tests and properties | `e2e-tests`, `agent-browser`, `playwright-best-practices`, `property-based-testing` |
| [Game development](bundle-game-development/README.md) | Phaser games, sprite production and optional fal.ai visual generation | `phaser-development`, `sprite-production`, `fal-visual-media` |
| [GitHub](bundle-github/README.md) | Issues, pull requests, approved resolutions and release readiness | `github-review`, `iss-audit`, `pr-audit`, `pr-post-audit`, `github-resolution`, `release-readiness` |
| [Project setup](bundle-project-setup/README.md) | Project tooling, hooks and release automation configuration | `project-setup`, `configure-pnpm`, `configure-prettier`, `configure-husky`, `release-automation`, `configure-release-please`, `configure-goreleaser` |
| [Language learning](bundle-language-learning/README.md) | Learner-led lessons, CEFR feedback and opt-in checkpoints | `language-tutor`, `language-assessment`, `language-conversation`, `language-grammar`, `language-vocabulary`, `language-pronunciation`, `language-progress`, `telc-exam-preparation` |
| [Writing](bundle-writing/README.md) | Technical documentation, editorial review and factual verification | `technical-writing`, `editorial-review`, `unslop`, `humanizer`, `getjv-finish`, `fact-check` |
| [Reflect](bundle-reflect/README.md) | Durable learnings, technical docs and public product guides | `reflect`, `reflect-learnings`, `reflect-docs`, `reflect-public-docs`, `docsmap` |
| [Agent tooling](bundle-agent-tooling/README.md) | Skill curation, catalog maintenance and project agent instructions | `skill-analyzer`, `skill-maintainer`, `agent-instructions` |

[Skill Hub](skill-hub/SKILL.md) sits outside the bundles and is included in every profile. Shared skills have one owning bundle and can be used by other bundles.

### Example requests

Use natural language or the direct skill invocation supported by your agent.

| Area | Example request | Start with |
| --- | --- | --- |
| Discovery | Find the skills I should use for this task. Recommend them only. | `skill-hub` |
| Core | Refine this feature request without expanding its scope. | `sharpen` |
| Engineering | Investigate this latency regression and propose the smallest fix with evidence. | `engineering-review` |
| Testing | Plan end-to-end coverage for a two-player lobby without launching a browser. | `e2e-tests` |
| Game development | Diagnose a Phaser scene that leaks resources on restart. | `phaser-development` |
| GitHub | Audit this open pull request for regressions before merging. | `pr-audit` |
| Project setup | Configure Release Please and GoReleaser for a Go CLI. | `release-automation` |
| Writing | Write an installation guide using the current CLI commands and flags. | `technical-writing` |
| Reflect | Review the latest merged PR for public documentation gaps and propose updates. | `reflect-public-docs` |
| Agent tooling | Assess an external skill collection for adoption without running its scripts. | `skill-analyzer` |

See [more routing examples](skill-hub/references/workflows.md) for possible complementary skills and actions to avoid.

## How discovery works

The agent can use native skill discovery when the runtime supports it. When the choice is unclear, ask for `skill-hub`. The Hub reads a compact [capability index](skill-hub/references/capabilities.md) with skill names, intended uses, limits, access notes and relationships. It checks what is available and selects only the relevant instructions.

```mermaid
flowchart TD
    A["Task"] --> B{"Skill already selected?"}
    B -->|Yes| C["Chosen skill"]
    B -->|No| H["Skill Hub"]
    H --> I["Capability index"]
    I --> R["Relevant skill or coordinator"]
    C --> V{"Skill available?"}
    R --> V
    V -->|Yes| S["Read selected SKILL.md"]
    V -->|No| F["Report gap or suggest fallback"]
    S --> D["Load relevant references or specialists as needed"]
```

For a recommendation-only request, the Hub explains its selection without doing the work. It should report unavailable skills and use a safe fallback when the task permits. The Hub leaves installation and tool permissions to the user and runtime.

### How bundles work together

Each bundle owns its skills. Coordinators choose relevant specialists within or across bundles, and every specialist can also be selected directly. Required relationships affect profile resolution, while optional and related relationships guide discovery. A coordinator chooses only the necessary specialists.

The manifest dependencies below describe profile composition and optional cross-bundle capabilities. Solid arrows are required bundle dependencies. Dashed arrows indicate optional bundle dependencies.

```mermaid
flowchart TD
    R["Reflect"] --> W["Writing"]
    R -.-> A["Agent tooling"]
    R -.-> E["Engineering"]
    A --> W
    A -.-> C["Core"]
    E -.-> C
    E -.-> T["Testing"]
    T -.-> E
    G["Game development"] -.-> E
    G -.-> T
    H["GitHub"] -.-> E
    H -.-> T
    H -.-> P["Project setup"]
```

For example, `reflect-public-docs` can identify public documentation gaps and propose updates. Once the changes are authorized, `technical-writing` prepares the draft and uses `fact-check` when the verification scope warrants it. After technical verification, `editorial-review` coordinates the applicable stages in order.

```mermaid
flowchart TD
    E["editorial-review"] --> U["unslop"]
    U --> H["humanizer (English prose)"]
    H --> G["getjv-finish (within scope)"]
```

The coordinator skips unavailable or inapplicable stages and avoids repeating completed stages. Configuration skills and review skills retain their own permission boundaries. Configuring release automation, for instance, never authorizes publication.

Read the [architecture guide](docs/architecture.md) for the relationship types, catalog structure and profile resolution rules.

## Installation profiles

Choose a profile to install the skills you need. Every profile includes the Hub. The installer selects complete skill directories from the generated index.

| Profile | Intended use |
| --- | --- |
| `full` | All active skills |
| `minimal` | Core and the Hub |
| `backend` | Backend engineering, testing, GitHub and project setup |
| `game-dev` | Game development, engineering and testing (fal.ai excluded by default) |
| `devops` | Engineering, GitHub and project setup |
| `github-review` | GitHub review, engineering and testing |
| `skill-curator` | Agent tooling, Core, reflection and writing |
| `language-learning` | Language tutor and seven specialists |
| `writing` | Writing and reflection |
| `hub-only` | The Hub only |

With `hub-only`, the agent needs access to a trusted checkout and permission to read the specialist instructions. If your agent requires native activation for those skills, install an appropriate profile.

Preview a different profile at the agent's configured directory.

```sh
python3 -I scripts/install-skills.py --profile game-dev --dest "$HOME/.agents/skills"
```

Repeat the command with `--apply` after reviewing the preview.

### Update or migrate an existing installation

Keep the same checkout so installed symbolic links continue to point to the source of truth. Pull updates and preview the migration before applying it.

```sh
git pull --ff-only
python3 -I scripts/install-skills.py --profile full --dest "$HOME/.agents/skills" --prune
python3 -I scripts/install-skills.py --profile full --dest "$HOME/.agents/skills" --prune --apply
```

Run the last command only after reviewing the preview. The installer updates known links and creates missing ones. With `--prune`, it removes recognized links to retired or out-of-profile skills. It does not recursively delete skill directories.

If the preview reports `conflict (preserved)`, an existing file, directory or unrecognized symbolic link occupies a selected skill's name. No changes are applied to that destination. Inspect the reported path, then move it outside the agent's discovery directories or remove it only if you have confirmed it is a disposable copy. Repeat the preview before applying.

If you use a custom loader such as `loadskills`, replace recursive `SKILL.md` searches with calls to the installer. See the [Fish wrapper](docs/installation.md#fish-loader-example) for multiple destinations and [conflict resolution](docs/installation.md#resolve-installation-conflicts) for a step-by-step migration.

After installation, reload skills if the runtime supports it or start a fresh session. Check the [native inventory](docs/installation.md#verify-installation) against the selected profile: a reload summary reports changes, not necessarily every loaded skill.

## Maintaining the collection

The Hub and the Skills Handbook use the same catalog metadata.

| File | Purpose |
| --- | --- |
| [catalog.yaml](catalog.yaml) | Registers active bundles and standalone skills |
| `bundle-*/bundle.yaml` | Lists owned skills, entrypoint and bundle dependencies |
| [capabilities.yaml](capabilities.yaml) | Describes use, avoid conditions, access and skill relationships |
| [provenance.yaml](provenance.yaml) | Records source revisions, adaptation type and license notices for every active skill |
| [profiles/](profiles/) | Defines installation selections and exclusions |
| [skill-hub/references/](skill-hub/references/) | Contains the Hub index, workflows and machine-readable installation index |
| [docs/skills-handbook.md](docs/skills-handbook.md) | Generated human-readable catalog |

When adding, moving, removing or changing a skill, follow [AGENTS.md](AGENTS.md) and the [contribution conventions](docs/conventions.md). Review any script changes against the [security policy](SECURITY.md) and [script access matrix](docs/script-registry.md).

With Python 3 and PyYAML available, run these commands from the repository root after reviewing changes.

```sh
python3 -I scripts/validate-catalog.py --generate
python3 -I scripts/validate-catalog.py
python3 -I scripts/test-catalog.py
```

The generator updates the capability index, installation index, handbook and attribution ledger. Commit those outputs with their source metadata. The [GitHub Actions workflow](.github/workflows/catalog.yml) checks generated indexes, relationship validity, profiles and installation tests. Do not edit generated files by hand or refresh script digests without reviewing the code.

### Curate new skills

Use [skill-analyzer](bundle-agent-tooling/skills/skill-analyzer/SKILL.md) for external candidates and [skill-maintainer](bundle-agent-tooling/skills/skill-maintainer/SKILL.md) to audit this collection. The analyzer can assess individual skills, scan bundles, compare upstream changes and propose adaptations without executing candidate content. See its [model configuration](bundle-agent-tooling/skills/skill-analyzer/config/models.yaml) for preferences and fallbacks.

The [review index](docs/index-review.md) records pinned sources and adoption decisions. Kept skills may need further adaptation. Quarantined and pending candidates stay outside activation. Removed and rejected decisions remain recorded to prevent accidental reintroduction.

See the [script maintenance guide](scripts/README.md) for execution policies and validation, and the [bundle review reference](bundle-agent-tooling/skills/skill-analyzer/references/bundle-review.md) for the candidate review workflow.

## License

The [MIT License](LICENSE) covers original work by Jhonatan Morais in this repository. Third-party material, including portions of adapted skills, remains subject to its own terms. Keep the notices bundled with each skill.

The [attribution ledger](ATTRIBUTIONS.md#active-skills) identifies the sources of each skill. Where it flags unconfirmed redistribution rights, obtain permission for the inherited material before redistributing it. The root license grants no rights to those portions.

## Acknowledgments

[JayRHa’s Language Tutor](https://github.com/JayRHa/agent-skills) informed the lesson design. See the [review](docs/review-language-2026-12-30.md).

My Skills began with [Fabio Akita's my-skills](https://github.com/akitaonrails/my-skills) and is independently maintained in [getJv/my-skills](https://github.com/getJv/my-skills). Thank you to the authors and communities whose work has informed this collection.

- Original ancestry: [Fabio Akita](https://github.com/akitaonrails/my-skills), [Addy Osmani's agent skills](https://github.com/addyosmani/agent-skills), and [oh-my-opencode-slim](https://github.com/alvinunreal/oh-my-opencode-slim).
- Engineering and agent workflows: [pstack](https://github.com/backnotprop/pstack), [Superpowers](https://github.com/obra/superpowers), [GStack](https://github.com/garrytan/gstack), [Sentry Skills](https://github.com/getsentry/skills), [Trail of Bits Skills](https://github.com/trailofbits/skills), and [Planning with Files](https://github.com/OthmanAdi/planning-with-files).
- Testing and writing: [agent-browser](https://github.com/vercel-labs/agent-browser), [Currents Playwright Best Practices](https://github.com/currents-dev/playwright-best-practices-skill), and [Humanizer](https://github.com/blader/humanizer).
- Game development: [Phaser](https://github.com/phaserjs/phaser), [Phaser Skills](https://github.com/phaserjs/skills), [OpenAI Game Studio](https://github.com/openai/plugins), [fal Skills](https://github.com/fal-ai-community/skills), and [Awesome Gamedev Agent Skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills).

The [attribution ledger](ATTRIBUTIONS.md) maps every active skill to its known sources, pinned revisions, adaptation type and applicable license evidence. It distinguishes adopted material from concepts and references. The [review index](docs/index-review.md) also records candidates that were evaluated but not adopted. Third-party notices remain in their respective directories; unconfirmed licensing is flagged rather than presumed.

The complete [Humanizer](https://github.com/blader/humanizer) 5.0.0 package is preserved in [vendor/humanizer](vendor/humanizer), outside the active bundle discovery paths. The Writing bundle contains its portable skill entrypoint. The validator checks that these copies stay synchronized.
