---
name: project-setup
description: Coordinate pnpm workspaces, Prettier formatting and Husky hooks for project bootstrap or configuration review.
---

# Project Setup

Read the selected specialists' installed SKILL.md instructions or bundled
siblings. Report missing capabilities and continue independent checks.
Do not install missing skills or repeat a completed review.

Inspect packageManager, lockfiles, workspace globs, scripts, existing hooks
and CI. Preserve the current package manager unless migration was requested.
In review mode report gaps without writing files or installing packages.

For approved setup select only requested steps in this order.

1. configure-pnpm for workspace membership and nonrecursive root scripts.
2. configure-prettier for check and fix commands and generated-file exclusions.
3. configure-husky after verifying the scripts its hooks invoke. Preserve
   existing hooks and confirm scope before changing commit metadata.

Do not rewrite unrelated lockfiles. If a prerequisite is missing, report
it before expanding scope. Verify changed scripts from the intended working
directory and summarize affected packages, hook behavior and checks.
