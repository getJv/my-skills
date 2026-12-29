# Design reliable game save and recovery guidance

## Problem and scope

Add a conditional design for games that actually persist state. Discover real data ownership, format and platform, trusted boundaries, version compatibility and user expectations before recommending changes. Specify atomic writes where available, recovery behavior, migrations, corrupt/missing-data handling and consent for backup/deletion. For online games distinguish retry-idempotency from domain-level uniqueness and use actual server transactional contracts; handle out-of-order saves and revision conflicts where relevant. Do not assume Monster Tavern implements these features.

Acceptance: hypothetical corrupted or interrupted save yields a documented recoverable or explicitly unrecoverable result without silently destroying prior data; duplicate request vs distinct same-reward requests are separate cases when such a domain exists; unsupported storage/platform is an explicit limitation. Existing shared-state tests from #15 and planning guidance #17 remain responsible for their scopes. No live/prod data or external services during tests.

## Implementation and verification

This is a design proposal only. The implementing agent should inspect the latest collection, source revision, relevant open/merged PRs and existing routing before editing. Locate the relevant skill in the current structure; do not prescribe a bundle layout. Keep direct invocation and single-agent fallback where applicable. Add positive, negative and ambiguous routing examples; run the repository catalog validator and relevant focused tests after implementation; report real live-harness coverage separately from static checks. Preserve user's changes and approval boundaries.

## Provenance

Concepts reviewed from [save-systems](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/skills/disciplines/save-systems/SKILL.md) at immutable revision `07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1`. Upstream uses [Apache-2.0](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/LICENSE) and [NOTICE](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/NOTICE); satisfy applicable license/notice and modified-file obligations before copying material. No upstream scripts, dependencies, hooks or assets are included in this proposal.
