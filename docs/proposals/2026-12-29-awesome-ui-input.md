# Add game input accessibility design guidance

## Problem and scope

Complement the existing game UI design #19 and Phaser design #21, rather than creating duplicate UI specialists. Document available actions and focus, keyboard/pointer/controller/touch only when supported, rebinding conflicts and accessible cues. Distinguish pressed, held and released input and define gameplay vs modal precedence according to the existing game contract; avoid forcing a DOM migration or arbitrary coverage percentages.

Acceptance: a hypothetical modal prevents unsupported input leakage while preserving intentional pause policy, returns focus as designed and reports devices not actually tested; remapping conflicts have an understandable resolution and do not silently discard settings. Tests use current E2E/playtest capabilities; preserve current visual design and user preferences. The separate input source is pinned at the same revision: https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/skills/disciplines/input-systems/SKILL.md.

## Implementation and verification

This is a design proposal only. The implementing agent should inspect the latest collection, source revision, relevant open/merged PRs and existing routing before editing. Locate the relevant skill in the current structure; do not prescribe a bundle layout. Keep direct invocation and single-agent fallback where applicable. Add positive, negative and ambiguous routing examples; run the repository catalog validator and relevant focused tests after implementation; report real live-harness coverage separately from static checks. Preserve user's changes and approval boundaries.

## Provenance

Concepts reviewed from [game-ui-ux and input-systems](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/skills/disciplines/game-ui-ux/SKILL.md) at immutable revision `07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1`. Upstream uses [Apache-2.0](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/LICENSE) and [NOTICE](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/NOTICE); satisfy applicable license/notice and modified-file obligations before copying material. No upstream scripts, dependencies, hooks or assets are included in this proposal.
