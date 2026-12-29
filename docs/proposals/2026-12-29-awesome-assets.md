# Expand 2D asset consistency beyond sprite animation

## Problem and scope

Complement PR #22's animation workflow with art-family consistency for tiles, backgrounds, icons and UI elements. Capture a concise visual brief, target dimensions, scale, palette, transparency, tiling/seams and provenance/license of supplied material. Inspect candidates over contrasting backgrounds and at in-game scale; distinguish actual alpha from a painted checkerboard and detect fully transparent/empty assets. Respect original visual direction and user-provided rights. Do not copy a specific protected game's artwork, require a particular generator or automatically send assets externally.

Acceptance: report concrete asset dimensions and evidence, preserve unrelated files and intentional offsets, flag unavailable tooling; no substitution of generated results with claims. The upstream Pillow utilities are untrusted candidates: review licensing, resource limits, overwrite behavior and synthetic transparency/grid tests before any reuse. Reconcile with #22; no parallel duplicate pipeline.

## Implementation and verification

This is a design proposal only. The implementing agent should inspect the latest collection, source revision, relevant open/merged PRs and existing routing before editing. Locate the relevant skill in the current structure; do not prescribe a bundle layout. Keep direct invocation and single-agent fallback where applicable. Add positive, negative and ambiguous routing examples; run the repository catalog validator and relevant focused tests after implementation; report real live-harness coverage separately from static checks. Preserve user's changes and approval boundaries.

## Provenance

Concepts reviewed from [create-game-assets](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/skills/disciplines/create-game-assets/SKILL.md) at immutable revision `07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1`. Upstream uses [Apache-2.0](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/LICENSE) and [NOTICE](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/NOTICE); satisfy applicable license/notice and modified-file obligations before copying material. No upstream scripts, dependencies, hooks or assets are included in this proposal.
