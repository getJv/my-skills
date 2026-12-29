# Release Automation

Use `$release-automation` to coordinate this workflow or invoke a specialist directly.

Manual routing check — `$release-automation configure versioning only` should produce configure-release-please alone, no publishing.

- [`release-automation`](skills/release-automation/SKILL.md)
- [`configure-release-please`](skills/configure-release-please/SKILL.md)
- [`configure-goreleaser`](skills/configure-goreleaser/SKILL.md)

## Specialist guidance

Two skills for configuring versioning, changelogs, and Go CLI artifact publishing in GitHub Actions:

- [`$configure-release-please`](skills/configure-release-please/SKILL.md) ([guide](skills/configure-release-please/README.md)) configures Conventional Commit versioning, release pull requests, and GitHub Releases. It works on its own for repositories that only need versioning, tags, and release notes.
- [`$configure-goreleaser`](skills/configure-goreleaser/SKILL.md) ([guide](skills/configure-goreleaser/README.md)) adds Go CLI binaries, `.tar.gz` archives, `checksums.txt`, manual artifact recovery, and temporary snapshot builds to a compatible release workflow.

Both skills default to **single-package repositories** and support **multi-module Go monorepos** (one `go.mod` per folder) as an **opt-in** mode.

## Install

Keep this bundle in a stable location. From the directory containing this README, link each skill into your personal skills directory:

```bash
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD/skills/configure-release-please" "$HOME/.agents/skills/"
ln -s "$PWD/skills/configure-goreleaser" "$HOME/.agents/skills/"
```

If either skill is already installed, check its existing location before replacing it. Keep each complete skill directory, including its `assets/` directory, when distributing the bundle.

## How to invoke

### Single-package repository (default)

- Versioning and GitHub Releases only:
  > Use `$configure-release-please` to configure releases in this project.
- Versioning plus Go CLI binaries:
  > Use `$configure-release-please` and `$configure-goreleaser` to configure releases in this project.
- Adding GoReleaser to an existing compatible release workflow:
  > Use `$configure-goreleaser` to add binary releases to this project.
- Moving an existing setup into `.config/`:
  > Use `$configure-release-please` and `$configure-goreleaser` to move the existing release config into `.config/`.

### Multi-module Go monorepo (opt-in)

State explicitly that the repository is a Go monorepo (or run the skills in a repository that already contains multiple independent `go.mod` files):

> Use `$configure-release-please` and `$configure-goreleaser` to configure releases for this Go monorepo (one independent `go.mod` per folder, e.g., `nats-mcp` and `github-issues-mcp`), with `<module>/vX.Y.Z` tags, a single consolidated release PR, and matrix publishing for released modules only.

## How monorepo mode works

- **Layout:** Release Please config and manifest live in `.config/`, and each Go CLI module gets its own GoReleaser config in `.config/goreleaser/<module>.yaml`. No root `go.mod` is assumed.
- **Individual releases, single PR:** Release Please tracks each module subdirectory independently (`"separate-pull-requests": false`). Only modules with qualifying commits inside their folder get bumped and included in the Release PR; untouched modules stay unchanged.
- **Go-compatible submodule tags:** Each module uses `"tag-separator": "/"` to produce `<module>/v0.1.0` tags, which Go requires for `go install` and `go get` on nested modules.
- **Dynamic matrix publishing with GoReleaser OSS (free):** On release creation, the Release Please job emits `any_released` and `releases_matrix` dynamically from `paths_released`. The `binaries` job fans out in parallel only for released modules, builds archives and checksums with free GoReleaser v2 OSS, and uploads them to each `<module>/vX.Y.Z` GitHub Release with `gh release upload` using `GITHUB_TOKEN` (zero paid licenses and zero extra secrets).

## Adding a new module to a monorepo

Once monorepo release automation is set up, adding a new Go CLI module does not require editing `.github/workflows/release-please.yml`:

1. Create the new module directory with its own `go.mod` (and register it in `go.work` if used locally).
2. Add its package entry to `.config/release-please-config.json`.
3. Add `.config/goreleaser/<module>.yaml` if the module publishes CLI binaries.
4. Commit changes using Conventional Commits scoped to the module (for example, `feat(slack-mcp): initial CLI`).

## Validation and GitHub reporting

Both skills validate generated configs and workflows locally (`jsonschema` / Release Please schemas, `actionlint`, `go test ./...`, `goreleaser check`, and `goreleaser build --snapshot --clean`) without running remote workflows, and report the exact GitHub permissions, variables, and optional secrets required.
