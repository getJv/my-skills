# `configure-release-please`

Human usage guide for [`SKILL.md`](SKILL.md). The skill configures [Release Please](https://github.com/googleapis/release-please) in GitHub Actions using the `.config/` directory layout, supporting single-package repositories by default, migrations of existing configs into `.config/`, and opt-in multi-module Go monorepos.

## What this skill configures

- `.config/release-please-config.json` — package definitions, release type, versioning, and tag format.
- `.config/release-please-manifest.json` — last published version per package (`{}` before the first release).
- `.config/README.md` — short note explaining the `.config/` directory (added if absent).
- `.github/workflows/release-please.yml` — GitHub Actions workflow running `googleapis/release-please-action@v4`.

## Modes

### 1. Single-package repository (default)

Used whenever you do not ask for a monorepo and the repository has a single package:

- Tracks `"."` at the repository root.
- Uses clean SemVer tags without a component prefix (for example, `v0.1.0`).
- Exposes `release_created` and `tag_name` outputs from the `release` job.

### 2. Multi-module Go monorepo (opt-in)

Activated when you explicitly ask for a monorepo setup or when inspection finds multiple independent `go.mod` files:

- Defines one entry under `packages` per module subdirectory (for example, `"nats-mcp"`, `"github-issues-mcp"`), with **no** `"."` root package.
- Configures every Go submodule with:
  - `"release-type": "go"`
  - `"component": "<module-path>"`
  - `"initial-version": "0.1.0"` (for unreleased modules)
  - `"include-v-in-tag": true`
  - `"include-component-in-tag": true`
  - `"tag-separator": "/"` — generates `<module>/v0.1.0` tags, which Go requires for `go install` and `go get` on subdirectory modules.
- Sets `"separate-pull-requests": false` explicitly so Release Please maintains **one consolidated Release PR** per cycle containing only the modules that had qualifying changes. Untouched modules are not bumped and do not appear in the PR.
- Uses dynamic workflow outputs (`any_released` and `releases_matrix`) derived from `paths_released` and `toJSON(steps.release.outputs)`, so adding new modules never requires editing `.github/workflows/release-please.yml`.

### 3. Migrating an existing setup to `.config/`

Locates the active Release Please config and manifest, moves them to `.config/release-please-config.json` and `.config/release-please-manifest.json`, preserves existing versions and tag conventions, and updates all workflow/CLI callers.

## Day-to-day workflow

- **Commit format:** Use Conventional Commits (`fix:` for patch, `feat:` for minor, `!` or `BREAKING CHANGE:` for major). When using squash merges, keep the squash commit title conventional.
- **Scoping commits in a monorepo:** Scope commits to the module folder name for readability (for example, `feat(nats-mcp): add stream filter` or `fix(github-issues-mcp): handle pagination`). Note that Release Please attributes commits by **changed file paths** inside each configured package directory — root-only files such as `go.work` or `.github/` do not belong to any module path and will not trigger unintended bumps.
- **Publishing a release:** Every push to the release branch updates the Release PR when qualifying commits land. Merging that Release PR causes the next run on the release branch to create the Git tag(s) and GitHub Release(s) automatically.

## Adding a new module to a monorepo

1. Create the module directory with its own `go.mod`.
2. Add a package entry under `packages` in `.config/release-please-config.json` (with `"tag-separator": "/"`).
3. If the module ships CLI binaries with GoReleaser, add `.config/goreleaser/<module>.yaml`.
4. Leave `.github/workflows/release-please.yml` untouched — `releases_matrix` discovers the new module automatically.

## GitHub setup and permissions

- `GITHUB_TOKEN` is provided automatically by GitHub Actions; the `release` job requests `contents: write`, `issues: write`, and `pull-requests: write`.
- Ensure **Settings → Actions → General → Workflow permissions** allows GitHub Actions to create and approve pull requests.
- `RELEASE_PLEASE_TOKEN` is optional (**Settings → Secrets and variables → Actions → Secrets**). Configure it only if you want CI checks to run automatically on Release PRs without manual approval (GitHub suppresses workflow triggers from the built-in `GITHUB_TOKEN`).

## Prompt examples

- Single package:
  > Use `$configure-release-please` to configure releases in this project.
- Monorepo:
  > Use `$configure-release-please` to configure releases for this Go monorepo with one `go.mod` per folder.
- Migration only:
  > Use `$configure-release-please` to move the existing Release Please config and manifest into `.config/`.
