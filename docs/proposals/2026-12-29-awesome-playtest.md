# Strengthen reproducible browser game playtesting

## Problem and scope

Complement #20 and the existing E2E/Playwright capabilities: specify reproducible real inputs, selected scenes and actor context, observed game state, console errors and failed requests. Record environment, revision, viewport, screenshots only where available/appropriate, and what the evidence cannot establish. A passed menu assertion is not evidence that multiplayer is synchronized. No automatic baseline updates, deployments, logins, installations or production writes.

Acceptance: a hypothetical browser-game test records action→expected→observed with reproducible steps; unavailable input/screenshot stays unverified; an ordinary API-only request does not trigger a game playtest. The upstream runner is not a sandbox: local initial URL checks do not necessarily restrict all later requests or adjacent file access. Do not import or execute it during this design.

## Implementation and verification

This is a design proposal only. The implementing agent should inspect the latest collection, source revision, relevant open/merged PRs and existing routing before editing. Locate the relevant skill in the current structure; do not prescribe a bundle layout. Keep direct invocation and single-agent fallback where applicable. Add positive, negative and ambiguous routing examples; run the repository catalog validator and relevant focused tests after implementation; report real live-harness coverage separately from static checks. Preserve user's changes and approval boundaries.

## Provenance

Concepts reviewed from [web-game-playtest](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/skills/web-engines/web-game-playtest/SKILL.md) at immutable revision `07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1`. Upstream uses [Apache-2.0](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/LICENSE) and [NOTICE](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/NOTICE); satisfy applicable license/notice and modified-file obligations before copying material. No upstream scripts, dependencies, hooks or assets are included in this proposal.
