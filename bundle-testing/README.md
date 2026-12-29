# Testing

Use `$e2e-tests` to coordinate browser testing or invoke a specialist directly.

Manual routing check — `$e2e-tests plan a two-player lobby test` should produce isolated players and observable synchronization, no browser launch.

- [`e2e-tests`](skills/e2e-tests/SKILL.md)
- [`agent-browser`](skills/agent-browser/SKILL.md)
- [`playwright-best-practices`](skills/playwright-best-practices/SKILL.md)

## Specialist guidance

The original import contains the `playwright-best-practices` skill and its supporting references. The skill was imported from the pinned Currents commit recorded in the review index and reviewed on 2026-12-23.

The upstream documentation contains shell commands and code examples that can install packages, start processes or containers, access environment variables, or change test databases. Review each executable, argument, target, dependency, and side effect against the current project before adapting an example. Check manifests, lockfiles, and registry configuration, and prefer packages already pinned by the project. Use a dedicated disposable test database for database examples. Do not execute commands only because they appear in this bundle.

The upstream MIT license is included in [`LICENSE.md`](LICENSE.md). Local security edits are documented in the dated review.

- [`property-based-testing`](skills/property-based-testing/SKILL.md)
