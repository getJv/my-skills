# E2E test skills

This bundle contains the `playwright-best-practices` skill and its supporting references. The skill was imported from the pinned Currents commit recorded in the review index and reviewed on 2026-12-23.

The upstream documentation contains shell commands and code examples that can install packages, start processes or containers, access environment variables, or change test databases. Review each executable, argument, target, dependency, and side effect against the current project before adapting an example. Check manifests, lockfiles, and registry configuration, and prefer packages already pinned by the project. Use a dedicated disposable test database for database examples. Do not execute commands only because they appear in this bundle.

The upstream MIT license is included in [`LICENSE.md`](LICENSE.md). Local security edits are documented in the dated review.
