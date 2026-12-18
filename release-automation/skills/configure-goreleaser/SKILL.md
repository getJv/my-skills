---
name: configure-goreleaser
description: Set up GoReleaser for Go CLI binaries, archives, checksums, artifact recovery, and snapshot builds, or migrate an existing GoReleaser config to .config/. Integrates with Release Please.
---

# Configure GoReleaser

## 1. Identify the build and release contract

Find the Go module, the CLI's `main` package, its binary name, existing release assets, and their consumers. Use the Go version from the project's `go.mod` or its existing CI setup. Preserve platforms, archive formats, asset names, version flags, CGO requirements, and build hooks already used by the project. If several CLIs are plausible and the intended one cannot be determined, confirm the target.

For a new Release Please integration, find the workflow job that creates the GitHub Release and exposes the selected package's `release_created` and `tag_name` outputs. If the repository lacks that workflow, apply `$configure-release-please` first when both are requested, or report it as the prerequisite. Keep a single publishing job for each release target.

## 2. Configure the artifacts

### Existing setup

When asked to configure GoReleaser or consolidate its files, apply the `.config/` layout to the existing setup. Keep the existing paths for a narrower change that does not involve the layout.

1. Find the active config via `--config` or `-f` in workflow action arguments, shell commands, and build scripts. For an implicit path, check the installed version's default config names in the command's working directory. For a GitHub Actions step, inspect the action's `workdir`. If callers are absent, look for established configs among tracked project files and exclude templates and examples. [GoReleaser action inputs](https://github.com/goreleaser/goreleaser-action#inputs)
2. Move the active config to `.config/goreleaser.yaml`. Keep its path if it is already wired under `.config/`. Resolve ambiguous sources and destination collisions before moving files. When separate release targets use distinct configs, preserve a distinct destination for each. Preserve the config contents, build working directory, and artifact names. Check any relative includes or auxiliary paths for changes in resolution after the move.
3. Update calls in workflows, scripts, and documented commands to pass `--config` with the new path relative to the existing working directory. For jobs that check out a release tag, resolve the config after checkout so recovery of a pre-migration tag uses its historical config path. Use the config present at the checked-out ref for snapshot jobs. If paths and references already use `.config/`, the migration is complete. After handling an existing setup, continue directly to local validation in step 4 unless the user also requested other release changes. Verify the config and artifact contract against the originals.

### New setup

Adapt [the GoReleaser v2 template](assets/.config/goreleaser.yaml) and add it as `.config/goreleaser.yaml`. If `.config/README.md` is absent, create it with a short explanation that the directory groups project tooling configuration and release metadata to keep the repository root uncluttered.

Set `project_name` and the `main` package path. For a new CLI, `APP_BINARY_NAME` overrides the executable name and the archive prefix. An unset or empty variable gives `app-bin`. For a project with an established name, keep its existing names or use the known name as the fallback in both templates. Keep the name stable across release recovery so that existing download URLs and checksums keep matching.

For a new pure-Go CLI, the defaults are `go test ./...`, Linux amd64 and arm64, `<binary>_<os>_<arch>.tar.gz`, and `checksums.txt`. Adjust `CGO_ENABLED` and the target matrix if the code needs C libraries. Add linker flags for project-specific version variables only if those symbols exist.

Use the Go version file and the GoReleaser config path that will be present at the checked-out release tag. Pass the config path with `--config` in both publishing and snapshot jobs. Resolve `--config` from the directory in which GoReleaser runs. The config file's directory does not change the build working directory. Adjust the action working directory and Go version file if the Go module lives in a subdirectory. To recover a release tagged before a config migration, use the config path present at that tag.

## 3. Add publishing and manual builds to the same workflow

Merge the `workflow_dispatch` inputs and the `binaries` and `snapshot` jobs from [the workflow fragment](assets/goreleaser-workflow.yml) into the release workflow. The publishing job expects a `release` job. If the existing job has another ID, update `needs` and the expressions that reference it. Preserve other workflow inputs and jobs. Ensure the release-creation job skips manual dispatches.

The publishing job runs after Release Please creates a release. It gets the exact tag from the selected package's job output, checks out that tag with full history, and publishes artifacts to the same GitHub Release. Keeping both jobs in one workflow allows the handoff even when `GITHUB_TOKEN` does not trigger a separate `release` workflow. GoReleaser keeps the existing release notes.

For repositories with immutable releases enabled, configure the selected Release Please package with `draft: true` and `force-tag-creation: true`. Set `release.use_existing_draft: true` in GoReleaser and keep `release.draft` false so it can upload to the draft and publish after the upload. Verify the policy from existing configuration or repository metadata when accessible, and report it as unverified when unavailable. [GoReleaser release options](https://goreleaser.com/customization/publish/scm/)

For a manual run, enter exactly one input. `tag_name` recovers artifacts for an existing release. The job verifies that the release exists and is editable before compiling from the source and config at that tag. If a partial upload left duplicate asset names, inspect the existing assets before retrying and keep replacement disabled unless the user authorizes replacing them.

`snapshot_tag` builds the selected workflow ref using a new tag created only in the runner's checkout. The read-only job runs `goreleaser build --snapshot` and uploads the binaries as an Actions artifact with one-day retention. The tag disappears with the runner, and Release Please keeps ownership of the published SemVer history. The config's `snapshot.version_template` uses the label as the snapshot version.

## 4. Validate and report GitHub setup

Run `actionlint` on the affected workflow, `go test ./...`, `goreleaser check "$config"`, and `goreleaser build --snapshot --clean --config "$config"` locally with the configured GoReleaser version and the resolved path in `config`. Check the target binaries and the archive and checksum names. For workflows that use the template inputs, test `APP_BINARY_NAME` unset and set, and simulate push, recovery, and temporary snapshot inputs, including a manual run with both inputs set. For a migration, verify config resolution for the current ref and any supported pre-migration recovery tag. Leave publishing and workflow dispatch for a separate authorized operation.

Report the exact workflow inputs, variables and secrets, where to configure them, and when they apply. In the template, `GITHUB_TOKEN` is supplied by Actions and the publishing job requests `contents: write`. Set the optional `APP_BINARY_NAME` under **Settings → Secrets and variables → Actions → Variables** to override the name. For manual runs, enter `tag_name` or `snapshot_tag` under **Actions → release workflow → Run workflow**. The GoReleaser template requires zero manually configured secrets. If the workflow also uses Release Please, include its separate token and repository settings in the same report. Highlight pending GitHub settings and omit credential values.
