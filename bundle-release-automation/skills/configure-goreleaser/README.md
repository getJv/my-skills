# `configure-goreleaser`

Human usage guide for [`SKILL.md`](SKILL.md). The skill integrates [GoReleaser v2](https://goreleaser.com/) (open-source / free distribution) into a Release Please GitHub Actions workflow to build and publish Go CLI binaries, `.tar.gz` archives, and `checksums.txt`, plus manual artifact recovery and snapshot builds.

## Optional distribution and obfuscation

`standard` remains the default and needs no new settings. Request `private-source-public-binaries` explicitly to configure a private source repository with a separate public binary distribution repository. The skill inspects the project, proposes a destination and Actions variable and secret names, and requests confirmation before editing. Garble defaults on for this strategy; `-literals` and `-tiny` are independent opt-ins. Garble can also be requested with standard distribution.

The [configuration and credential guide](references/private-distribution.md) describes the approval flow, least-privilege fine-grained PAT and GitHub App options, rotation, single-build publication, verification and recovery. Public publication requires project-specific implementation and validation; the existing workflow fragments cover standard publication only.

## When to use this skill

- **Use `$configure-goreleaser`** when you want GitHub Releases to include prebuilt CLI binaries (`.tar.gz` archives + `checksums.txt`) so users do not need Go installed.
- **Skip it** for pure Go libraries or modules intended only for `go install` / `go get` — `$configure-release-please` alone is sufficient.

## What this skill configures

- **Single-module repository (default):**
  - `.config/goreleaser.yaml`
  - Merges `workflow_dispatch` inputs (`tag_name`, `snapshot_tag`) and the `binaries` and `snapshot` jobs into `.github/workflows/release-please.yml`.
- **Multi-module Go monorepo (opt-in):**
  - One config file per CLI module at `.config/goreleaser/<module-path>.yaml` (for example, `.config/goreleaser/nats-mcp.yaml` and `.config/goreleaser/github-issues-mcp.yaml`).
  - Merges `workflow_dispatch` inputs (`tag_name`, `snapshot_tag`, `module_path`) and matrix-based `binaries` plus per-module `snapshot` jobs into the monorepo Release Please workflow.

## Why monorepo mode uses per-module configs with GoReleaser OSS (free)

GoReleaser itself is free and open-source (`distribution: goreleaser`), requiring **zero paid licenses and zero manual secrets**. However, the top-level `monorepo:` YAML block (`tag_prefix` / `dir`) is a **GoReleaser Pro-only** feature and fails validation in the free OSS binary. GoReleaser OSS also does not template `project_name` and rejects `/` characters in SemVer tags (such as `nats-mcp/v0.1.0`).

To keep monorepo publishing 100% free and reliable, this skill uses a tested OSS pattern:

1. Each CLI module has its own small config file in `.config/goreleaser/<module>.yaml` (explicit `project_name`, `binary`, archive name, and `changelog.disable: true` since Release Please owns release notes).
2. On `push`, the `binaries` job expands `strategy.matrix` from `needs.release.outputs.releases_matrix`. It publishes released CLI modules and skips entries without a matching `.config/goreleaser/<module>.yaml`, such as shared Go libraries.
3. For each module, the runner checks out `<module>/vX.Y.Z`, verifies `<module>/go.mod` (no root `go.mod` is assumed), creates a runner-local SemVer tag `vX.Y.Z` (never pushed), sets up Go from `<module>/go.mod`, and runs `goreleaser release --skip=publish --clean` inside `workdir: <module>`.
4. The workflow reads `dist/artifacts.json` and uploads the generated archives and `checksums.txt` directly to the existing `<module>/vX.Y.Z` GitHub Release via `gh release upload` using `GITHUB_TOKEN` (preserving Release Please's release notes and refusing duplicate overwrites unless explicitly authorized).

*(If a repository explicitly pays for and requests GoReleaser Pro with `GORELEASER_KEY`, `SKILL.md` documents the Pro alternative as well.)*

## Manual workflow runs (`workflow_dispatch`)

Open **Actions → Release Please → Run workflow** and use one mode at a time:

### Artifact recovery (`tag_name`)

Rebuilds and uploads missing assets for an existing editable GitHub Release without creating a new release:

- **Single module:** enter `tag_name` (e.g., `v0.1.0`), leave `snapshot_tag` empty.
- **Monorepo:** enter `tag_name` (e.g., `nats-mcp/v0.1.0`), leave `snapshot_tag` empty. `module_path` is derived automatically from the tag prefix (and can optionally be provided if a module's component name differs from its directory path).

### Temporary snapshot build (`snapshot_tag`)

Builds binaries from the selected branch/ref without creating a GitHub Release or pushing a tag, and uploads them as a GitHub Actions artifact retained for 1 day:

- **Single module:** enter `snapshot_tag` (e.g., `v0.1.0-rc1`), leave `tag_name` empty. Artifact name: `go-snapshot`.
- **Monorepo:** enter `snapshot_tag` without `/` (e.g., `0.1.0-rc1`) and `module_path` (e.g., `nats-mcp`), leave `tag_name` empty. Artifact name: `go-snapshot-<module-slug>`.

## Adding a new CLI module to a monorepo

1. Create `<module>/go.mod` and your `main` package.
2. Add `<module>` to `.config/release-please-config.json`.
3. Copy an existing module config to `.config/goreleaser/<module>.yaml` and update `project_name`, `builds[].id`, `binary`, and `archives[].name_template`.
4. Leave `.github/workflows/release-please.yml` unchanged.

## GitHub setup and secrets

- **Standard strategy secrets required:** none (uses the built-in `GITHUB_TOKEN` with `contents: write` on `binaries` and `contents: read` on `snapshot`).
- **Optional repository variable (single-module template only):** `APP_BINARY_NAME` under **Settings → Secrets and variables → Actions → Variables** to override the default binary/archive name.

## Prompt examples

- Single Go CLI (with Release Please):
  > Use `$configure-release-please` and `$configure-goreleaser` to configure releases in this project.
- Go monorepo (with Release Please):
  > Use `$configure-release-please` and `$configure-goreleaser` to configure releases for this Go monorepo (one `go.mod` per folder).
- Migration to `.config/`:
  > Use `$configure-goreleaser` to move the existing GoReleaser config into `.config/`.
