# Install skills into your agents

Use one trusted, stable checkout of this repository on each machine where
agents run. After reviewing and merging updates, pull them into that checkout.
The installer uses only Python 3 standard library and the checked-in generated
index. Maintenance and CI use PyYAML separately.

From the checkout root, preview first:

```sh
python3 -I scripts/install-skills.py --profile full --dest "$HOME/.agents/skills"
```

Apply after reviewing the plan:

```sh
python3 -I scripts/install-skills.py --profile full --dest "$HOME/.agents/skills" --apply
```

Add `--prune` to both commands to include retired and out-of-profile links
recognized as belonging to **this checkout**. No actual directory, local copy,
customization, unrelated link or link pointing to another checkout is removed.
A collision prevents all planned writes until resolved manually. The installer
is intended for an exclusive maintenance session; do not run competing installers
or move the source checkout while applying. Keep the destination outside this repo.

## Choose a profile

See [the handbook](skills-handbook.md) for profile counts and skill purposes.
Full includes every active skill. Minimal includes Core plus the Hub. Backend,
game-dev, devops, github-review, skill-curator and writing select their relevant
domains. Game-dev excludes the paid fal.ai provider skill by default.
Hub-only installs only skill-hub; selected specialist instructions need a
trusted accessible checkout and a runtime that permits reading them. Do not
expect a copied Hub or remote-only agent to discover those instructions
automatically. Use a native profile when portability matters.

## Runtime directories

Choose the actual discovery directory of each installed CLI. The examples are
documented defaults; versions, environment variables and profile settings can
change behavior. Avoid installing duplicate copies of the same names into
multiple directories a single CLI scans.

| Runtime | Typical user directory | Workspace or note |
| --- | --- | --- |
| Codex | `~/.agents/skills` | `.agents/skills` in the consuming project |
| Gemini CLI | `~/.gemini/skills` or `~/.agents/skills` | `.gemini/skills` or `.agents/skills` |
| OpenCode | `~/.config/opencode/skills` or `~/.agents/skills` | `.opencode/skills` or `.agents/skills` |
| Claude Code | `~/.claude/skills` | `.claude/skills` |
| Antigravity | `~/.gemini/config/skills` | `.agents/skills` |
| Hermes | `~/.hermes/skills` | Configurable external skill directories; use a separate profile directory if desired |

For example, select a backend profile on Hermes and game development for
a consuming workspace:

```sh
python3 -I scripts/install-skills.py --profile backend --dest "$HOME/.hermes/skills"
python3 -I scripts/install-skills.py --profile game-dev --dest /path/to/game/.agents/skills
```

Repeat with `--apply` after inspection. On a remote VPS maintain its own trusted
checkout; links to your laptop do not work there. If a CLI cannot follow links,
use its supported link/install mechanism or copy complete selected directories
and remember to refresh copies manually. Keep reference files and assets.

Start a fresh session and inspect the runtime's skills list or ask it to
find `skill-hub`. Gemini supports `/skills list` and `/skills reload`.
Hermes supports its skills list and a new session. Check the actual native
inventory, then ask for a routing recommendation without execution. Live
availability is not established by the repository validator.

Sources: [Codex](https://developers.openai.com/codex/skills/),
[Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/),
[OpenCode](https://opencode.ai/docs/skills/),
[Claude Code](https://code.claude.com/docs/en/skills),
[Antigravity](https://antigravity.google/docs/skills/),
[Hermes](https://hermesagent.com/docs/user-guide/features/skills).

## Migrate an existing load skill script

Replace recursive directory scanning with the catalog-selected directories.
For scripts that already know their own destinations, obtain an absolute
newline-delimited list from the installer:

```sh
python3 -I scripts/install-skills.py --profile full --list
```

Prefer calling the installer once per destination if the existing script
manages symbolic links. It recognizes the former bundle paths and historical
top-level skill links. Use `--prune` only to remove known collection links
you no longer want. Inspect any unfamiliar or copied files first. In a shell
wrapper use quoted arguments; do not use recursive `find -name SKILL.md`, which
can install nested vendored packages or non-catalog material.

Saved prompts referring to `clonedeps` should use `dependency-inspection`.
Replace `release` with `release-readiness` for readiness checks and follow
the consuming project's authorized publication procedure for actual releases.
`fact-check` and `verification-planning` retain their names. The former
bundle-e2e-tests, bundle-github-review and bundle-release-automation paths
have moved. Most other skill names are unchanged.
