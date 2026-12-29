---
name: configure-release-please
description: Set up Release Please in GitHub Actions for Conventional Commit versioning, changelogs, release pull requests, and GitHub Releases, migrate an existing config and version manifest to .config/, or configure an opt-in multi-module Go monorepo. Use alone or before configure-goreleaser for Go CLIs.
---

# Configure Release Please

## 1. Inspect the repository

Identify the default or requested release branch, package layout, language manifests, existing release automation, and the last published version and tag for each package. Use the GitHub default branch when available and `refs/remotes/origin/HEAD` or an established release workflow when working offline. Confirm the branch or package only if the evidence leaves multiple plausible targets.

Keep single-package repositories on the standard flow by default. Activate **monorepo mode (opt-in)** only when the user explicitly requests a monorepo setup (for example, a Go monorepo with one module per subdirectory) or when repository inspection discovers multiple independent `go.mod` files (ignoring `vendor/`, `testdata/`, and example directories). Confirm the included module directories only if some modules are ambiguous or should remain unreleased.

Keep existing release workflows and conventions where possible. If another tool owns versioning or releases, identify how it will be replaced before enabling Release Please for the same package and branch.

## 2. Configure the version and changelog

### Existing setup

When asked to configure Release Please or consolidate its files, apply the `.config/` layout to the existing setup. Keep the existing paths for a narrower change that does not involve the layout.

1. Find the active Release Please steps in workflows, including reusable workflows, and any CLI invocations in scripts. Resolve repository-relative `config-file` and `manifest-file` inputs. For v4 manifest mode, omitted inputs default to `release-please-config.json` and `.release-please-manifest.json` at the repository root. If callers are absent, look for an established config and manifest pair among the tracked project files and exclude templates and examples. If the action is configured inline with `release-type` and has no active file pair, report that there are no files to move. Treat conversion to manifest mode as a separate configuration change. [Release Please action inputs](https://github.com/googleapis/release-please-action#action-inputs)
2. Move the active config and version manifest to `.config/release-please-config.json` and `.config/release-please-manifest.json`, respectively. Keep the paths of files already wired under `.config/`. Resolve missing sources, ambiguous references, and destination collisions before moving the pair. Preserve the contents, especially manifest versions, package keys, bootstrap settings, and tag conventions.
3. Update all affected workflow inputs and CLI references together. Keep the existing workflow, release branches, and downstream outputs. If the files and references already use `.config/`, the migration is complete. After handling an existing setup, continue directly to local validation in step 4 unless the user also requested other release changes. Confirm that the moved files match their original contents.

### New setup (single package — default)

- Place [the config](assets/.config/release-please-config.json) and [the manifest](assets/.config/release-please-manifest.json) at `.config/release-please-config.json` and `.config/release-please-manifest.json`. Add the [directory README](assets/.config/README.md) at `.config/README.md` if absent. These are tracked project files. The `$schema` describes the expected JSON for editors and validation. The `packages` keys are relative to the repository root, even when the JSON is under `.config/`. The template is for one Go module at `.`.
- For a project with no published releases, use `initial-version: "0.1.0"` with an empty version manifest. `{}` means there is no previous release version to use as the starting point for the next SemVer calculation. Release Please writes the proposed version into the manifest in its first release PR, for example `{ ".": "0.1.0" }`. For a new single-package project, use tags such as `v0.1.0` without a component prefix. If the project already publishes releases, seed each package key from its last verified release, without a leading `v`. Preserve the existing tag format, version files, and changelog location. Use `bootstrap-sha` only when the existing tag or release history cannot establish the required first changelog boundary.
- Explain to contributors that Release Please reads the commits that land on the release branch. Use `fix:` for patches, `feat:` for minor releases, and `!` or a `BREAKING CHANGE:` footer for breaking releases under the default strategy. With squash merges, keep the resulting commit title and body conventional. A push only updates the release PR when the changes qualify under the configured strategy. Merging the release PR triggers creation of the tag and GitHub Release on the next push to the release branch.

### Monorepo setup (opt-in)

Use this mode only when monorepo mode is activated in step 1.

- Adapt [the monorepo config template](assets/.config/release-please-monorepo-config.json) to `.config/release-please-config.json` and place [the manifest](assets/.config/release-please-manifest.json) at `.config/release-please-manifest.json`. Add the [directory README](assets/.config/README.md) at `.config/README.md` if absent.
- Add one entry under `packages` for each independent module subdirectory (for example, `"nats-mcp"` or `"services/nats-mcp"`). Do **not** define a `"."` root package.
- For every Go module in a subdirectory, set:
  - `"release-type": "go"`
  - `"component": "<module-path>"` (matching the subdirectory path unless an existing release history uses a different component name)
  - `"initial-version": "0.1.0"` for modules with no published releases yet
  - `"include-v-in-tag": true`
  - `"include-component-in-tag": true`
  - `"tag-separator": "/"` so Release Please creates `<path>/v0.1.0` tags, which Go requires for `go install` and `go get` on subdirectory modules
- Set `"separate-pull-requests": false` explicitly at the top level of `.config/release-please-config.json`. Release Please opens a single consolidated release PR per cycle containing **only** the modules with qualifying commits; untouched modules keep their current versions and do not appear in the PR.
- Keep `.config/release-please-manifest.json` as `{}` when no module has been released yet, or seed only already-released module paths from their last verified `<path>/vX.Y.Z` tag without the leading prefix and `v`.
- Document the commit convention for contributors: use Conventional Commits scoped to the module folder name (for example, `feat(nats-mcp): add stream filter` or `fix(github-issues-mcp): handle pagination`). Clarify that Release Please attributes commits by **changed file paths** inside each configured package directory, so root-only files such as `go.work`, `.github/`, or top-level docs do not belong to any module path and will not trigger unintended version bumps.

## 3. Wire GitHub Actions

### Single package (default)

Use [the workflow template](assets/release-please.yml) for a new `.github/workflows/release-please.yml`. Set `config-file` and `manifest-file` to the actual paths from the repository root. Replace `main` in both the push filter and `target-branch` if needed. If an existing workflow already runs Release Please, update its job in place. Keep `release_created` and `tag_name` available to downstream jobs. The template uses the root package outputs. For a selected non-root package in a single-target workflow, map that package's `<path>--release_created` and `<path>--tag_name` step outputs to the same job outputs.

### Monorepo (opt-in)

Use [the monorepo workflow template](assets/release-please-monorepo.yml) for `.github/workflows/release-please.yml` instead of hardcoding per-module outputs. Its `release` job reads `steps.release.outputs.paths_released` and `toJSON(steps.release.outputs)` via step environment variables and exposes two dynamic outputs for downstream matrix jobs:

- `any_released`: `"true"` when at least one configured module was released on that push, otherwise `"false"`.
- `releases_matrix`: compact JSON array of objects `{"path":"<dir>","component":"<name>","tag":"<dir>/vX.Y.Z"}` containing only the modules actually released in that run.

### Adding a new module to a monorepo

Document this checklist in the repository (for example, in `.config/README.md` or the root README) so contributors can add modules without editing the workflow:

1. Create the new module directory with its own `go.mod` (and register it in `go.work` if used locally).
2. Add the module's package entry to `.config/release-please-config.json` with `release-type: "go"`, `component`, `initial-version: "0.1.0"`, `include-v-in-tag: true`, `include-component-in-tag: true`, and `tag-separator: "/"`.
3. If the module publishes CLI binaries with GoReleaser, add `.config/goreleaser/<module-path>.yaml`.
4. Leave `.github/workflows/release-please.yml` unchanged; the dynamic `releases_matrix` output picks up the new module automatically.

When the request includes Go CLI artifacts, apply `$configure-goreleaser` after this step. It consumes these outputs from the same workflow.

## 4. Validate and report GitHub setup

Validate the JSON against the [Release Please config and manifest schemas](https://github.com/googleapis/release-please/tree/main/schemas) and the workflow with `actionlint`. Check the package strategy, bootstrap version or existing release baseline, event filter, and output names. In monorepo mode, also verify that there is no `"."` root package, `"separate-pull-requests": false` is set, every Go submodule sets `"tag-separator": "/"` with `"include-component-in-tag": true` and `"include-v-in-tag": true`, and the workflow exposes `any_released` and `releases_matrix`. Validate locally without running the release action or dispatching a workflow. By default, deliver the working-tree changes and the GitHub setup report. Remote changes require a separate request.

Report the exact names from the resulting workflow, where to configure them, and when they are needed:

- `GITHUB_TOKEN` is supplied by GitHub Actions. Report the Release Please job's `contents`, `issues`, and `pull-requests` permissions and whether the repository or organization needs to allow GitHub Actions to create pull requests under **Settings → Actions → General → Workflow permissions**.
- In the template, `RELEASE_PLEASE_TOKEN` is an optional secret under **Settings → Secrets and variables → Actions → Secrets**. Configure it for a PAT with access to the target repository and write permissions for Contents, Issues, and Pull requests if PR checks must run without manual workflow approval. An existing GitHub App installation-token flow can also provide the token directly. For an App flow, report the actual App ID variable, private-key secret, and installation permissions it uses. With the built-in token, GitHub may require approval to run checks on release PRs created or updated by automation. [GitHub token behavior](https://docs.github.com/en/actions/concepts/security/github_token)
- Include any additional secrets or variables actually used in the workflow. State explicitly when no manual variables or secrets are required. Identify GitHub settings that remain to be verified and omit all credential values.
