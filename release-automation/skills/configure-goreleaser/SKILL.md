---
name: configure-goreleaser
description: Use when a Go CLI needs GoReleaser to build and attach binaries, archives, or checksums to GitHub Releases. Also use to add manual artifact recovery or temporary snapshot builds. Integrates with Release Please.
---

# Configure GoReleaser

## 1. Identify the build and release contract

Find the Go module, the CLI's `main` package, its binary name, existing release assets, and their consumers. Use the Go version from the project's `go.mod` or its existing CI setup. Preserve platforms, archive formats, asset names, version flags, CGO requirements, and build hooks already used by the project. If several CLIs are plausible and the intended one cannot be determined, confirm the target.

Find the workflow job that creates the GitHub Release and exposes the selected package's `release_created` and `tag_name` outputs. If the repository lacks that workflow, apply `$configure-release-please` first when both are requested, or report it as the prerequisite. Keep a single publishing job for each release target.

## 2. Configure the artifacts

For a new setup, adapt [the GoReleaser v2 template](assets/.config/goreleaser.yaml) and add it as `.config/goreleaser.yaml`. If `.config/README.md` is absent, create it with a short explanation that the directory groups project tooling configuration and release metadata to keep the repository root uncluttered. When updating an existing GoReleaser setup, keep its config path unless a migration is requested.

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

Run `actionlint` on the combined workflow, `go test ./...`, `goreleaser check .config/goreleaser.yaml`, and `goreleaser build --snapshot --clean --config .config/goreleaser.yaml` locally with the configured GoReleaser version and actual config path. Check the target binaries and the archive and checksum names in the config with `APP_BINARY_NAME` unset and set. Simulate push, recovery, and temporary snapshot inputs, including a manual run with both inputs set. Leave publishing and workflow dispatch for a separate authorized operation.

Report the exact workflow inputs, variables and secrets, where to configure them, and when they apply. In the template, `GITHUB_TOKEN` is supplied by Actions and the publishing job requests `contents: write`. Set the optional `APP_BINARY_NAME` under **Settings → Secrets and variables → Actions → Variables** to override the name. For manual runs, enter `tag_name` or `snapshot_tag` under **Actions → release workflow → Run workflow**. The GoReleaser template requires zero manually configured secrets. If the workflow also uses Release Please, include its separate token and repository settings in the same report. Highlight pending GitHub settings and omit credential values.
