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
