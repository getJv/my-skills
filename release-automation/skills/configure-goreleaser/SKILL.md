---
name: configure-goreleaser
description: Set up GoReleaser for Go CLI binaries, archives, checksums, artifact recovery, and snapshot builds, migrate an existing GoReleaser config to .config/, or configure an opt-in multi-module Go monorepo with matrix publishing. Integrates with Release Please; supports opt-in Garble and private-source public-binary distribution.
---

# Configure GoReleaser

## Distribution and obfuscation selection

Use `standard` by default, with obfuscation disabled. Preserve all existing behavior when the user asks only to configure GoReleaser. Activate `private-source-public-binaries` only on explicit request. This strategy defaults to Garble enabled and retains private release publication; it requires interactive configuration and approval before project edits. A request for Garble alone enables independent obfuscation with standard distribution. In either case ask separately about `-literals` and `-tiny`, both defaulting to false; explain their tradeoffs. Follow [the private distribution and Garble reference](references/private-distribution.md) for inspection, confirmation, credentials, implementation and validation. Its approval requirement applies when configuring the opt-in strategy; it does not apply to ordinary standard setups.

For the private strategy, do not enable production publication until the full publication contract and recovery path in the reference have been implemented and verified for the project. Adapt existing workflow jobs rather than replacing the release manager. The supplied standard workflow fragments are not a complete implementation of dual publication; do not claim otherwise. If the necessary publication and verification logic cannot be implemented and validated, report the limitation and leave public publication disabled.

## 1. Identify the build and release contract

Find the Go module(s), each CLI's `main` package, its binary name, existing release assets, and their consumers. Use the Go version from the project's `go.mod` (or each module's `<module>/go.mod` in a monorepo) or its existing CI setup. Preserve platforms, archive formats, asset names, version flags, CGO requirements, and build hooks already used by the project. If several CLIs are plausible and the intended target(s) cannot be determined, confirm with the user.

Keep single-module repositories (one `go.mod` at the repository root) on the standard flow by default. Activate **monorepo mode (opt-in)** only when the user explicitly requests a Go monorepo setup (multiple Go modules with one `go.mod` per folder) or when repository inspection discovers multiple independent `go.mod` files (ignoring `vendor/`, `testdata/`, and example directories) paired with a monorepo Release Please configuration.

For a new Release Please integration:

- **Single package (default):** find the workflow job that creates the GitHub Release and exposes `release_created` and `tag_name` outputs.
- **Monorepo (opt-in):** find the workflow job that exposes `any_released` and `releases_matrix` (array of `{"path","component","tag"}` objects).

If the repository lacks that workflow, apply `$configure-release-please` first when both are requested, or report it as the prerequisite.

## 2. Configure the artifacts

### Existing setup

When asked to configure GoReleaser or consolidate its files, apply the `.config/` layout to the existing setup. Keep the existing paths for a narrower change that does not involve the layout.

1. Find the active config via `--config` or `-f` in workflow action arguments, shell commands, and build scripts. For an implicit path, check the installed version's default config names in the command's working directory. For a GitHub Actions step, inspect the action's `workdir`. If callers are absent, look for established configs among tracked project files and exclude templates and examples. [GoReleaser action inputs](https://github.com/goreleaser/goreleaser-action#inputs)
2. Move the active config to `.config/goreleaser.yaml`. Keep its path if it is already wired under `.config/`. Resolve ambiguous sources and destination collisions before moving files. When separate release targets use distinct configs, preserve a distinct destination for each (for example, `.config/goreleaser/<module>.yaml`). Preserve the config contents, build working directory, and artifact names. Check any relative includes or auxiliary paths for changes in resolution after the move.
3. Update calls in workflows, scripts, and documented commands to pass `--config` with the new path relative to the existing working directory. For jobs that check out a release tag, resolve the config after checkout so recovery of a pre-migration tag uses its historical config path. Use the config present at the checked-out ref for snapshot jobs. If paths and references already use `.config/`, the migration is complete. After handling an existing setup, continue directly to local validation in step 4 unless the user also requested other release changes. Verify the config and artifact contract against the originals.

### New setup (single module — default)

Adapt [the GoReleaser v2 template](assets/.config/goreleaser.yaml) and add it as `.config/goreleaser.yaml`. If `.config/README.md` is absent, create it with a short explanation that the directory groups project tooling configuration and release metadata to keep the repository root uncluttered.

Set `project_name` and the `main` package path. For a new CLI, `APP_BINARY_NAME` overrides the executable name and the archive prefix. An unset or empty variable gives `app-bin`. For a project with an established name, keep its existing names or use the known name as the fallback in both templates. Keep the name stable across release recovery so that existing download URLs and checksums keep matching.

For a new pure-Go CLI, the defaults are `go test ./...`, Linux amd64 and arm64, `<binary>_<os>_<arch>.tar.gz`, and `checksums.txt`. Adjust `CGO_ENABLED` and the target matrix if the code needs C libraries. Add linker flags for project-specific version variables only if those symbols exist.

Use the Go version file and the GoReleaser config path that will be present at the checked-out release tag. Pass the config path with `--config` in both publishing and snapshot jobs. Resolve `--config` from the directory in which GoReleaser runs. The config file's directory does not change the build working directory. Adjust the action working directory and Go version file if the Go module lives in a subdirectory. To recover a release tagged before a config migration, use the config path present at that tag.

### Monorepo setup (opt-in)

Use this mode only when monorepo mode is activated in step 1.

- Standardize one GoReleaser v2 config file per Go CLI module at `.config/goreleaser/<module-path>.yaml` (mirroring nested paths if used, for example `.config/goreleaser/nats-mcp.yaml` or `.config/goreleaser/services/nats-mcp.yaml`), adapted from [the per-module GoReleaser template](assets/.config/goreleaser/module.yaml). If `.config/README.md` is absent, create it with a short explanation of `.config/`.
- **Why per-module files instead of a single templated config with `monorepo:`:** in GoReleaser v2 OSS (`distribution: goreleaser`, zero paid license or secrets), the top-level `monorepo:` block (`tag_prefix` and `dir`) is a **GoReleaser Pro-only** feature and fails validation (`field monorepo not found in type config.Project`). In addition, `project_name` is not template-expanded and GoReleaser OSS rejects `/` in SemVer tags. Keeping one `.config/goreleaser/<module-path>.yaml` per module sets explicit `project_name`, `builds[].id`, `binary`, `main`, `archives[].name_template`, and module-specific CGO/ldflags cleanly while keeping zero manual secrets.
- In each module config, set `changelog.disable: true` because Release Please owns per-module changelogs and GitHub Release notes. Keep `before.hooks: [go test ./...]` and `builds[].main` relative to the module directory because GoReleaser runs with `workdir: <module-path>`.
- Never assume a `go.mod` exists at the repository root. Always point `actions/setup-go` `go-version-file` at `<module-path>/go.mod`.
- **Optional GoReleaser Pro path:** if a repository explicitly opts into GoReleaser Pro (`distribution: goreleaser-pro` with a `GORELEASER_KEY` secret), per-module `.config/goreleaser/<module-path>.yaml` files can instead declare `monorepo: { tag_prefix: "<module-path>/", dir: "<module-path>" }` and publish directly via `goreleaser release --clean` without the `gh release upload` step. Do not use Pro unless the user asks for it.

## 3. Add publishing and manual builds to the same workflow

### Single module (default)

Merge the `workflow_dispatch` inputs and the `binaries` and `snapshot` jobs from [the workflow fragment](assets/goreleaser-workflow.yml) into the release workflow. The publishing job expects a `release` job. If the existing job has another ID, update `needs` and the expressions that reference it. Preserve other workflow inputs and jobs. Ensure the release-creation job skips manual dispatches.

The publishing job runs after Release Please creates a release. It gets the exact tag from the selected package's job output, checks out that tag with full history, and publishes artifacts to the same GitHub Release. Keeping both jobs in one workflow allows the handoff even when `GITHUB_TOKEN` does not trigger a separate `release` workflow. GoReleaser keeps the existing release notes.

For repositories with immutable releases enabled, configure the selected Release Please package with `draft: true` and `force-tag-creation: true`. Set `release.use_existing_draft: true` in GoReleaser and keep `release.draft` false so it can upload to the draft and publish after the upload. Verify the policy from existing configuration or repository metadata when accessible, and report it as unverified when unavailable. [GoReleaser release options](https://goreleaser.com/customization/publish/scm/)

For a manual run, enter exactly one input. `tag_name` recovers artifacts for an existing release. The job verifies that the release exists and is editable before compiling from the source and config at that tag. If a partial upload left duplicate asset names, inspect the existing assets before retrying and keep replacement disabled unless the user authorizes replacing them.

`snapshot_tag` builds the selected workflow ref using a new tag created only in the runner's checkout. The read-only job runs `goreleaser build --snapshot` and uploads the binaries as an Actions artifact with one-day retention. The tag disappears with the runner, and Release Please keeps ownership of the published SemVer history. The config's `snapshot.version_template` uses the label as the snapshot version.

### Monorepo (opt-in)

Merge the `workflow_dispatch` inputs and the `binaries` and `snapshot` jobs from [the monorepo workflow fragment](assets/goreleaser-monorepo-workflow.yml) into the monorepo Release Please workflow. Keep `release` gated to `github.event_name == 'push'`.

- **`binaries` (matrix publishing and recovery):**
  - On `push`, when `needs.release.outputs.any_released == 'true'`, `strategy.matrix.release` expands `fromJson(needs.release.outputs.releases_matrix)` and builds/publishes in parallel **only** the modules released in that cycle (`fail-fast: false`).
  - On `workflow_dispatch` with `tag_name` (and empty `snapshot_tag`), the matrix runs a single recovery entry for `inputs.tag_name` (`<module-path>/vX.Y.Z`), deriving `module_path` from the tag prefix (or using `inputs.module_path` if explicitly provided).
  - For each matrix entry, the job verifies the release exists and is editable (`isImmutable == false`), checks out `refs/tags/<module-path>/vX.Y.Z` with `fetch-depth: 0` and `persist-credentials: false`, verifies `<module-path>/go.mod` and `.config/goreleaser/<module-path>.yaml`, creates a runner-local SemVer tag (`vX.Y.Z`, stripped from the `<module-path>/` prefix), sets up Go from `<module-path>/go.mod`, runs GoReleaser v2 OSS with `workdir: <module-path>` and `args: release --skip=publish --clean --config ${{ github.workspace }}/.config/goreleaser/<module-path>.yaml` (`GORELEASER_CURRENT_TAG=vX.Y.Z`), and uploads all produced `Archive` and `Checksum` files from `<module-path>/dist/artifacts.json` to the existing `<module-path>/vX.Y.Z` GitHub Release using `gh release upload` (without `--clobber`, preserving existing release notes and refusing duplicate overwrites unless authorized).
  - If the monorepo mixes Go CLIs with non-CLI packages (such as shared libraries), the supplied workflow checks the current push commit for `.config/goreleaser/<module-path>.yaml` before release verification and skips entries without a config. Manual recovery still fails when the selected module has no config. If preferred, filter non-CLI modules out of `releases_matrix` earlier instead.
  - For repositories with immutable releases enabled, configure each Release Please package with `draft: true` and `force-tag-creation: true`; after `gh release upload` attaches the assets to the draft release, publish it with `gh release edit --repo "$GITHUB_REPOSITORY" --draft=false -- "$RELEASE_TAG"`.
- **`snapshot` (per-module manual build):**
  - Requires `snapshot_tag` (without `/`, because GoReleaser OSS validates SemVer-safe characters) and `module_path`, with `tag_name` left empty.
  - Checks out the ref, sets up Go from `<module-path>/go.mod`, runs `goreleaser build --snapshot --clean --config ${{ github.workspace }}/.config/goreleaser/<module-path>.yaml` in `workdir: <module-path>` with `GORELEASER_CURRENT_TAG=v0.0.0-snapshot` (so existing `<module-path>/vX.Y.Z` tags on `HEAD` do not break GoReleaser OSS tag parsing) and `SNAPSHOT_TAG`, and uploads `<module-path>/dist/*/*` as artifact `go-snapshot-<module-slug>` with one-day retention.

## 4. Validate and report GitHub setup

### Local validation

- **Single module (default):** run `actionlint` on the affected workflow, `go test ./...`, `goreleaser check "$config"`, and `goreleaser build --snapshot --clean --config "$config"` locally with the configured GoReleaser version and the resolved path in `config`. Check the target binaries and the archive and checksum names. For workflows that use the template inputs, test `APP_BINARY_NAME` unset and set, and simulate push, recovery, and temporary snapshot inputs, including a manual run with both inputs set. For a migration, verify config resolution for the current ref and any supported pre-migration recovery tag.
- **Monorepo (opt-in):** run `actionlint` on the merged workflow, and for each configured Go module directory `<module>`, run inside `<module>`:
  - `go test ./...`
  - `goreleaser check --config "<repo-root>/.config/goreleaser/<module>.yaml"`
  - `GORELEASER_CURRENT_TAG=v0.0.0-snapshot SNAPSHOT_TAG=0.1.0-rc1 goreleaser build --snapshot --clean --config "<repo-root>/.config/goreleaser/<module>.yaml"`
  - Verify that the workflow never references a root `go.mod`, that matrix expressions handle both `push` and `workflow_dispatch`, that push entries without a GoReleaser config skip every release/build/upload step, that recovery with a missing config fails clearly, and that snapshot artifacts are named per module.

Leave publishing and workflow dispatch for a separate authorized operation.

### Report GitHub setup

Report the exact workflow inputs, variables and secrets, where to configure them, and when they apply. In both templates, `GITHUB_TOKEN` is supplied by Actions and the publishing job requests `contents: write`. For single-module workflows using the template, set the optional `APP_BINARY_NAME` under **Settings → Secrets and variables → Actions → Variables** to override the name. For manual runs, enter `tag_name` or `snapshot_tag` (plus `module_path` in monorepo mode) under **Actions → release workflow → Run workflow**. Both OSS GoReleaser templates require zero manually configured secrets. If the workflow also uses Release Please, include its separate token and repository settings in the same report. Highlight pending GitHub settings and omit credential values.
