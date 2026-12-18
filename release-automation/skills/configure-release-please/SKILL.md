---
name: configure-release-please
description: Set up Release Please in GitHub Actions for Conventional Commit versioning, changelogs, release pull requests, and GitHub Releases, or migrate an existing config and version manifest to .config/. Use alone or before configure-goreleaser for a Go CLI.
---

# Configure Release Please

## 1. Inspect the repository

Identify the default or requested release branch, package layout, language manifests, existing release automation, and the last published version and tag for each package. Use the GitHub default branch when available and `refs/remotes/origin/HEAD` or an established release workflow when working offline. Confirm the branch or package only if the evidence leaves multiple plausible targets.

Keep existing release workflows and conventions where possible. If another tool owns versioning or releases, identify how it will be replaced before enabling Release Please for the same package and branch.

## 2. Configure the version and changelog

### Existing setup

When asked to configure Release Please or consolidate its files, apply the `.config/` layout to the existing setup. Keep the existing paths for a narrower change that does not involve the layout.

1. Find the active Release Please steps in workflows, including reusable workflows, and any CLI invocations in scripts. Resolve repository-relative `config-file` and `manifest-file` inputs. For v4 manifest mode, omitted inputs default to `release-please-config.json` and `.release-please-manifest.json` at the repository root. If callers are absent, look for an established config and manifest pair among the tracked project files and exclude templates and examples. If the action is configured inline with `release-type` and has no active file pair, report that there are no files to move. Treat conversion to manifest mode as a separate configuration change. [Release Please action inputs](https://github.com/googleapis/release-please-action#action-inputs)
2. Move the active config and version manifest to `.config/release-please-config.json` and `.config/release-please-manifest.json`, respectively. Keep the paths of files already wired under `.config/`. Resolve missing sources, ambiguous references, and destination collisions before moving the pair. Preserve the contents, especially manifest versions, package keys, bootstrap settings, and tag conventions.
3. Update all affected workflow inputs and CLI references together. Keep the existing workflow, release branches, and downstream outputs. If the files and references already use `.config/`, the migration is complete. After handling an existing setup, continue directly to local validation in step 4 unless the user also requested other release changes. Confirm that the moved files match their original contents.

### New setup

- Place [the config](assets/.config/release-please-config.json) and [the manifest](assets/.config/release-please-manifest.json) at `.config/release-please-config.json` and `.config/release-please-manifest.json`. Add the [directory README](assets/.config/README.md) at `.config/README.md` if absent. These are tracked project files. The `$schema` describes the expected JSON for editors and validation. The `packages` keys are relative to the repository root, even when the JSON is under `.config/`. The template is for one Go module at `.`.
- For a project with no published releases, use `initial-version: "0.1.0"` with an empty version manifest. `{}` means there is no previous release version to use as the starting point for the next SemVer calculation. Release Please writes the proposed version into the manifest in its first release PR, for example `{ ".": "0.1.0" }`. For a new single-package project, use tags such as `v0.1.0` without a component prefix. If the project already publishes releases, seed each package key from its last verified release, without a leading `v`. Preserve the existing tag format, version files, and changelog location. Use `bootstrap-sha` only when the existing tag or release history cannot establish the required first changelog boundary.
- Explain to contributors that Release Please reads the commits that land on the release branch. Use `fix:` for patches, `feat:` for minor releases, and `!` or a `BREAKING CHANGE:` footer for breaking releases under the default strategy. With squash merges, keep the resulting commit title and body conventional. A push only updates the release PR when the changes qualify under the configured strategy. Merging the release PR triggers creation of the tag and GitHub Release on the next push to the release branch.

## 3. Wire GitHub Actions

Use [the workflow template](assets/release-please.yml) for a new `.github/workflows/release-please.yml`. Set `config-file` and `manifest-file` to the actual paths from the repository root. Replace `main` in both the push filter and `target-branch` if needed. If an existing workflow already runs Release Please, update its job in place. Keep `release_created` and `tag_name` available to downstream jobs. The template uses the root package outputs. For a selected non-root package, map that package's `<path>--release_created` and `<path>--tag_name` step outputs to the same job outputs. Use a separate output pair for each package when publishing multiple packages.

When the request includes Go CLI artifacts, apply `$configure-goreleaser` after this step. It consumes these outputs from the same workflow.

## 4. Validate and report GitHub setup

Validate the JSON against the [Release Please config and manifest schemas](https://github.com/googleapis/release-please/tree/main/schemas) and the workflow with `actionlint`. Check the package strategy, bootstrap version or existing release baseline, event filter, and output names. Validate locally without running the release action or dispatching a workflow. By default, deliver the working-tree changes and the GitHub setup report. Remote changes require a separate request.

Report the exact names from the resulting workflow, where to configure them, and when they are needed:

- `GITHUB_TOKEN` is supplied by GitHub Actions. Report the Release Please job's `contents`, `issues`, and `pull-requests` permissions and whether the repository or organization needs to allow GitHub Actions to create pull requests under **Settings → Actions → General → Workflow permissions**.
- In the template, `RELEASE_PLEASE_TOKEN` is an optional secret under **Settings → Secrets and variables → Actions → Secrets**. Configure it for a PAT with access to the target repository and write permissions for Contents, Issues, and Pull requests if PR checks must run without manual workflow approval. An existing GitHub App installation-token flow can also provide the token directly. For an App flow, report the actual App ID variable, private-key secret, and installation permissions it uses. With the built-in token, GitHub may require approval to run checks on release PRs created or updated by automation. [GitHub token behavior](https://docs.github.com/en/actions/concepts/security/github_token)
- Include any additional secrets or variables actually used in the workflow. State explicitly when no manual variables or secrets are required. Identify GitHub settings that remain to be verified and omit all credential values.
