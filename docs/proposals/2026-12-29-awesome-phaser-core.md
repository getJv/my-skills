# Add version-aware Phaser debugging to the existing design

## Problem and scope

Complement the Phaser design in PR #21, rather than introduce a competing specialist. Inspect the active project's Phaser version, JS/TS and dependency lock before selecting any API; Phaser 3 and 4 examples are not interchangeable. Investigate scene lifecycle and transitions, preload/cache keys, input focus and key-release behavior, cleanup of listeners on restart, and duplicate canvas/HMR symptoms only when relevant. Preserve the existing engine, architecture and tests.

Acceptance: a Phaser 3 project is not migrated or given version-4-only calls; restart tests detect duplicate subscriptions where applicable; missing version or runtime is reported. Use actual project tests and no mandatory install. The implementation agent must reconcile this with the then-current result of #21.

## Implementation and verification

This is a design proposal only. The implementing agent should inspect the latest collection, source revision, relevant open/merged PRs and existing routing before editing. Locate the relevant skill in the current structure; do not prescribe a bundle layout. Keep direct invocation and single-agent fallback where applicable. Add positive, negative and ambiguous routing examples; run the repository catalog validator and relevant focused tests after implementation; report real live-harness coverage separately from static checks. Preserve user's changes and approval boundaries.

## Provenance

Concepts reviewed from [phaser-core](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/skills/web-engines/phaser-core/SKILL.md) at immutable revision `07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1`. Upstream uses [Apache-2.0](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/LICENSE) and [NOTICE](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/NOTICE); satisfy applicable license/notice and modified-file obligations before copying material. No upstream scripts, dependencies, hooks or assets are included in this proposal.
