---
name: configure-husky
description: Add or update Husky Git hooks for pre-commit lint and format checks and commit-message agent coauthor cleanup.
---

# Configure Husky

Install and configure Husky in the target project, preserving its package manager, existing lifecycle scripts, and unrelated hooks. The default setup includes a `pre-commit` hook, a `commit-msg` hook, and the helper script that removes known AI-agent coauthor trailers.

## Inspect the project first

- Find the Git root with `git rev-parse --show-toplevel`, the package manifest that owns the project, the selected package manager, and any existing Husky dependency or hook setup.
- Read the existing `prepare` script and all files in `.husky/`. Check `git config --get core.hooksPath` before changing hook registration.
- Preserve existing lifecycle behavior and hook commands. Merge the requested checks into existing hooks instead of overwriting them. Do not remove hooks or package-manager configuration unrelated to Husky.
- For a monorepo, normally configure Husky once at the Git root and make the hooks invoke the root scripts. If the `package.json` is below the Git root, follow Husky's nested-project setup and account for the working directory in each hook.

## Install and register Husky

- Use the project's existing package manager and Husky version. If Husky is absent, add it as a development dependency with that package manager; do not introduce a second package manager.
- On a fresh setup, use the installed Husky CLI's recommended initialization flow, then replace or merge its generated sample hook with the templates below. When Husky is already configured, update the existing setup in place.
- Ensure `package.json` has a `prepare` script that runs Husky. Merge `husky` into any existing `prepare` command rather than replacing it. Preserve environment guards or other setup the project already uses.
- Register the hooks from the Git root. Husky does not install hooks in a parent directory automatically when the package is nested; use the documented nested-project `prepare` command in that case.

## Add the three hook files

Copy these templates from this skill into the target repository's `.husky/` directory, adapting only for the existing project setup:

- [`commit-msg`](assets/.husky/commit-msg) runs the coauthor cleanup helper against Git's commit message file.
- [`pre-commit`](assets/.husky/pre-commit) runs `pnpm lint && pnpm format:check` by default. Keep these commands when the project uses pnpm and provides those scripts. If the package manager or script names differ, update the hook to call the project's equivalent checks; do not leave a hook that references missing commands.
- [`remove-agent-coauthors.js`](assets/.husky/remove-agent-coauthors.js) removes only recognized AI-agent `Co-authored-by` trailers and preserves human coauthors and other commit-message content.

The helper uses CommonJS. If the project has `"type": "module"`, save it as `remove-agent-coauthors.cjs` and update `commit-msg` to reference the `.cjs` file, or convert the helper fully to ESM. Do not leave CommonJS `require` calls in a `.js` file interpreted as ESM.

The `pre-commit` template intentionally fails if linting or format checks fail. If those scripts do not exist yet, report the missing commands and either add explicit project-approved placeholder scripts or leave the hook pending; do not silently skip checks or install lint tools without being asked.

## Validate and report

- Review the resulting package manifest and hook diffs to confirm existing `prepare` behavior and other hooks remain intact.
- Run the package manager's `prepare` script when the project is a Git repository and Husky is installed. Confirm `core.hooksPath` points to Husky's active hook directory and verify both hook files reference the intended commands.
- Do not create a commit or run the project's lint, formatting, or test suites unless the user asks for that verification.
- Report the package manager, Husky install/registration, both hook behaviors, any script names adapted, and any missing lint or format commands.

For version-specific setup details, consult Husky's [Get started](https://typicode.github.io/husky/get-started.html), [How To](https://typicode.github.io/husky/how-to.html), and [nested-project guidance](https://typicode.github.io/husky/how-to.html#project-not-in-git-root-directory).
