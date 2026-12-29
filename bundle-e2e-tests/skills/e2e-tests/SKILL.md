---
name: e2e-tests
description: Plan end-to-end coverage, explore browser behavior or implement reproducible Playwright tests.
---

# E2E Tests

Read the selected specialists' installed SKILL.md instructions or bundled
siblings. Report missing capabilities and continue independent checks.
Do not install missing skills or repeat a completed review.

Identify the target environment, user journeys, actors and expected outcomes.
Read the project's test setup and existing coverage. For planning, return a
matrix by screen, action, observable result and failure case without running
tests. For exploration use agent-browser on authorized targets. For durable
tests, flaky failures or CI use playwright-best-practices.

For multiplayer scenarios isolate each player in a separate browser context.
Wait for observable shared state and assert each player's view. Avoid fixed
sleeps. Keep credentials and session data out of reports. Use disposable
fixtures and avoid production writes. Never execute upstream examples blindly.
Report reproduction steps, assertions, cleanup and what remains unverified.

## Evidence for completion

For each material claim, identify the relevant test or observation, the tested
revision or environment, the actual outcome and any missing evidence. A menu
assertion does not establish multiplayer synchronization. Never call skipped,
failed or pending checks passing. Reuse an existing result only when its inputs
and environment still support the claim; rerun focused checks when material
inputs changed. Report untested behavior and avoid mandatory full-suite reruns
for unrelated changes.

Concept: [verification-before-completion](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md).
