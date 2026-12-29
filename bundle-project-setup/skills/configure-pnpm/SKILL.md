---
name: configure-pnpm
description: Configure a project to use pnpm, including the root package manifest, workspace membership, and consistent development, test, formatting, and lint scripts.
---

# Configure pnpm

Set up the repository to use pnpm while preserving its existing package layout, tools, and working commands.

## Inspect the project

- Read the root `package.json`, package manifests in likely app or package directories, lockfiles, CI commands, and existing scripts before editing.
- Treat the root `package.json` as the primary manifest. Create it if missing, using the repository's real name and existing runtime conventions; do not move the root manifest into a child directory.
- Choose standalone mode for one package. Use workspace mode when the user requests it or the repository contains multiple independent package projects. Ignore nested fixtures, examples, generated output, and test samples unless they are actual workspace projects.
- Preserve existing scripts and package-manager conventions unless they conflict with the requested pnpm command names. Do not install a formatter, linter, test runner, or task orchestrator just to fill a script slot.

## Configure a workspace when needed

- Create `pnpm-workspace.yaml` at the repository root and list the actual package paths under `packages`, using globs that include the intended projects and exclude unrelated directories. pnpm uses this file to define workspace membership; the root package is included automatically.
- Keep a `package.json` in the repository root and in every workspace project. Give workspace packages distinct names when their tools or scripts use package-name filtering.
- Keep the root package `private: true` when it is only an orchestrator. Preserve a publishable root package if it is itself a product.
- Keep the root as the command entry point. Add the common script names to workspace projects that support those tasks, and make the root scripts dispatch to them. Recursive `run` excludes the workspace root by default; do not enable `includeWorkspaceRoot` for wrappers that call the same script name, since that can recurse back into the root wrapper.
- If root-level application code also needs a task, retain its implementation under a distinct local script and compose it explicitly with the child-package command. For long-running root and child development processes, use an existing project orchestrator or a carefully targeted command; do not make a recursive wrapper call itself.

## Keep the command names consistent

Keep the following command names available from the root in both standalone and workspace mode. Add the matching names to each child package that supports the task:

| Script | Purpose |
| --- | --- |
| `dev` | Local development server or watch process |
| `test` | Unit tests only |
| `test:pw` | Playwright end-to-end tests |
| `format:fix` | Apply formatting fixes |
| `format` | Check formatting, when supported |
| `lint:fix` | Apply safe static-analysis fixes |
| `lint` | Run static analysis without fixes |

In standalone mode, point these names directly to the repository's installed tools and established commands. Keep `test` for unit tests and `test:pw` for Playwright; do not silently combine the suites. If a root command has no implementation yet, use a visible placeholder that exits nonzero and explains what is missing. In a workspace, if no child currently supports a root command, use the same kind of root placeholder instead of letting an `--if-present` wrapper silently do nothing.

In workspace mode, use root scripts to fan out to child scripts. A suitable starting point is:

```json
{
  "scripts": {
    "dev": "pnpm --recursive --parallel --if-present run dev",
    "test": "pnpm --recursive --if-present run test",
    "test:pw": "pnpm --recursive --if-present run test:pw",
    "format": "pnpm --recursive --if-present run format",
    "format:fix": "pnpm --recursive --if-present run format:fix",
    "lint": "pnpm --recursive --if-present run lint",
    "lint:fix": "pnpm --recursive --if-present run lint:fix"
  }
}
```

Adapt this set to the project. `--if-present` lets a workspace package omit a task it does not support. Use `--parallel` for `dev` and only for other tasks that are independent across packages. Leave tests in pnpm's dependency-aware recursive order by default; Playwright suites may share ports, services, or state, so do not parallelize them without checking the project setup.

For packages with no formatter or linter yet, keep the standardized script name with a visible placeholder that exits nonzero and says which tool needs configuring. Replace it when the project selects a tool. Do not silently report successful formatting or linting when nothing ran. Use `format:fix`/`lint:fix` for write operations and the unsuffixed names for checks. A child package may omit tasks that do not apply to it, such as `dev` in a library package.

Use `--filter` when a user wants to target a package or a package and its workspace dependencies, for example `pnpm --filter @scope/web run test` or `pnpm --filter '@scope/web...' run test`. Keep the default root commands aimed at all applicable workspace projects.

## Align pnpm metadata and other entry points

- Set the root `packageManager` field to the pnpm version already selected by the repository or environment; do not guess a version. Preserve existing `engines`, Node version files, dependency versions, and scripts unrelated to this setup.
- Keep or generate `pnpm-lock.yaml` through pnpm when the requested migration requires a lockfile update. Inspect old lockfiles and package-manager declarations before migration; do not remove another manager's lockfile until pnpm installation and the intended manager transition are clear.
- Update only the affected install and script commands in CI or project docs so they agree with the selected pnpm setup. Preserve unrelated workflow behavior.
- Follow the official pnpm references for [workspaces](https://pnpm.io/workspaces), [recursive commands](https://pnpm.io/cli/recursive), [script execution](https://pnpm.io/cli/run), and [filter selectors](https://pnpm.io/filtering) when behavior depends on the installed pnpm version.

## Validate and report

- Check that the root manifest is valid JSON, workspace patterns match the intended package manifests, and each required root command maps to a real child script or an explicit pending-tool placeholder.
- If lockfile generation or migration is part of the task and permitted, use pnpm to update it and inspect the resulting diff. Do not run project test suites unless the user asks for testing.
- Report whether the result is standalone or a workspace, the package paths included, the root command behavior, any missing tools represented by placeholders, and any CI or lockfile work still pending.
