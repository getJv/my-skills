---
name: configure-prettier
description: Configure Prettier as a project formatting check, including package scripts, ignore rules, and existing quality gates.
---

# Configure Prettier

Set up Prettier as a repeatable formatting check while preserving the project's package manager, workspace layout, editor settings, and existing quality gates.

## Inspect the project

- Find the Git root and identify the package manifest that owns the project. Read its package-manager declaration, scripts, existing Prettier dependency and configuration, `.editorconfig`, ignore files, workspace structure, and current CI or commit-hook checks.
- Preserve existing Prettier options, ignore patterns, scripts, and quality checks unless they conflict with the requested setup. Do not overwrite another formatter's configuration without checking how the project uses it.
- For a workspace, identify the intended formatting boundary and root command behavior. Keep the root command usable from the repository root.

## Install and configure Prettier

- Reuse the installed Prettier version when available. Otherwise, add Prettier as a development dependency with the project's selected package manager. Do not introduce a second package manager or guess a version for project metadata.
- Configure `endOfLine` as `"auto"` in the Prettier configuration. Preserve other existing choices and use `.prettierrc.json` for a new root configuration.
- Create or update `.prettierignore` using patterns grounded in the repository. Include generated output, dependency or tool caches, vendored code, binary or unsupported files, and generated lockfiles when those exist and should not be formatted. Preserve existing entries. Do not exclude maintained source files to make the check pass.
- Prettier already ignores Git metadata and `node_modules`, and it also reads `.gitignore` by default. Avoid duplicating these defaults unless custom ignore-path options replace them.

## Add the formatting commands

Add or update these scripts in the package manifest that owns the formatting check:

| Script | Command | Behavior |
| --- | --- | --- |
| `format` | `prettier --check .` | Check formatting without changing files |
| `format:fix` | `prettier --write .` | Apply formatting |

Use the project's package manager to invoke them. If the project uses pnpm, keep `pnpm format` as the check and `pnpm format:fix` as the write command. When `configure-pnpm` is also in scope, follow its root and workspace script conventions, keep these names consistent, and make root wrappers target only the intended packages without recursing into themselves.

If the repository already has an aggregate `check`, `quality`, or `validate` script, include `format` in it without replacing its existing work. Add the read-only `format` command to existing CI or commit-hook quality gates using the selected package manager. Keep `format:fix` as a developer command; do not make CI or hooks rewrite files. Preserve the existing checks. If no automated quality gate exists, expose `format` as the check command and report that; do not create a CI workflow or hook unless the request includes that work.

Do not run `format:fix` across existing project files unless the user asks for an initial formatting pass or the request clearly includes one. Run the check when appropriate and report existing formatting failures separately from configuration problems.

## Keep a clean root when needed

The conventional root files `.prettierrc.json` and `.prettierignore` are easiest for Prettier and editor integrations to discover. If the project values a clean root or already groups configuration under `.config`, the CLI can use custom paths, for example:

```text
.config/prettierrc.json
.config/.prettierignore
```

Pass `--config .config/prettierrc.json` to both scripts and pass `--ignore-path .config/.prettierignore` as well. A custom `--ignore-path` replaces Prettier's default ignore-file selection; include existing ignore files such as `.gitignore` with additional `--ignore-path` options when the installed Prettier version supports multiple paths. Otherwise, preserve those patterns in the custom ignore file or keep `.prettierignore` at the root. Align editor integrations with the custom paths. If the project's editors cannot use them reliably, keep the standard files at the root.

See Prettier's [configuration](https://prettier.io/docs/configuration), [CLI](https://prettier.io/docs/cli), and [ignore](https://prettier.io/docs/ignore) documentation for path and editor behavior.

## Validate and report

- Confirm the configuration is valid JSON and includes `"endOfLine": "auto"`.
- Confirm `format` checks and `format:fix` writes, the ignore rules cover the repository's actual generated or unsupported content, and workspace/root commands reach the intended files.
- Confirm any existing CI or commit-hook gate calls the check command and that the project's editor integration can find the chosen configuration and ignore paths.
- Report the package manager, configuration and ignore locations, script behavior, quality gates updated, and any pre-existing files that fail the formatting check.
