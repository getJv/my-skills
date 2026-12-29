# Design: game-specific playtesting

## Problem and comparison

The existing E2E router and Playwright skill already cover browser automation, multiple browser contexts, canvas and screenshot testing. What is missing is a game-specific player-experience checklist and a coherent way to report visual/gameplay findings. Adapt the useful playtest concepts without replacing or duplicating the established browser/test specialists.

Source: [OpenAI game-playtest](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/game-studio/skills/game-playtest/SKILL.md) and [playtest checklist](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/game-studio/references/playtest-checklist.md).

## Proposed behavior

Use an existing relevant testing skill or a small direct specialist after the implementer determines current ownership; do not prescribe a bundle. Identify the game, authorized environment, builds/revisions, input modes, playable actions and any disposable user/session data. Select only applicable steps:

- Boot to the first actionable screen; exercise core actions and relevant screen transitions.
- Inspect HUD/readability on canvas, visual states, sprite alignment, feedback, input/focus, menus, pause/resume and screen resizing. Inspect accessibility/reduced motion when supported.
- For multiplayer, use isolated contexts and assert each relevant player's observed result. Reuse existing E2E evidence; [PR #15](https://github.com/getJv/my-skills/pull/15) added interruption/recovery test guidance; verify its current form before extending it.
- Prefer existing project automation. Capture screenshots or recordings only when available and authorized, exclude secrets, and state what visual evidence could not establish. If canvas visual inspection is unavailable, do not claim visual correctness; offer a feasible manual verification path.
- Report each issue with reproducible steps, environment, severity, observed/expected behavior, evidence and likely subsystem only when supported. Separate failures, hypotheses and untested states.

## Acceptance and scenarios

1. For a Phaser game: cover start, loading, lobby, pause and return if present; never invent screens or claim all paths work from one screenshot.
2. A two-player request uses separate sessions and reports mismatch; passing a menu test does not prove synchronization.
3. An unavailable browser/screenshot produces a partial result and clear manual steps; no destructive test against production.
4. A non-game API test stays with the existing E2E/API workflow. No automatic dependency installation or replacing tests.
5. Reuse existing fixtures and respect user data, permissions, accessible UI and expected game behavior. Verify routing/examples, links and catalog; distinguish actual browser tests from static review.

The upstream manifest declares MIT, but the reviewed tree did not show a license file. Confirm attribution/terms before substantial reuse and preserve shared reference links. This design does not add a skill, move files, impose bundles or run a playtest.
