# Design a game jam planning capability

## Problem and scope

A time-limited game jam has requirements that ordinary task decomposition does not fully cover. Design an independently callable capability that reads the actual rules, theme, deadline and timezone; identifies platform, team and allowed assets; creates a minimal playable slice with priorities and an explicit cut list; reserves time for feedback, packaging and testing in a clean environment. Treat time allocations as adjustable, not fixed percentages. Preserve existing projects and ask for missing rules only when consequential.

Acceptance: a hypothetical jam yields a timeline anchored to the supplied deadline and scoped build→play→win/loss→restart when applicable; absent rules are marked unknown; a non-jam feature request does not activate the workflow. Submission, account access, uploads and third-party tools need their own user authorization. Reconcile with current planning and playtest capabilities; no mandated bundle or file layout.

## Implementation and verification

This is a design proposal only. The implementing agent should inspect the latest collection, source revision, relevant open/merged PRs and existing routing before editing. Locate the relevant skill in the current structure; do not prescribe a bundle layout. Keep direct invocation and single-agent fallback where applicable. Add positive, negative and ambiguous routing examples; run the repository catalog validator and relevant focused tests after implementation; report real live-harness coverage separately from static checks. Preserve user's changes and approval boundaries.

## Provenance

Concepts reviewed from [game-jam](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/skills/workflows/game-jam/SKILL.md) at immutable revision `07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1`. Upstream uses [Apache-2.0](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/LICENSE) and [NOTICE](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/NOTICE); satisfy applicable license/notice and modified-file obligations before copying material. No upstream scripts, dependencies, hooks or assets are included in this proposal.
