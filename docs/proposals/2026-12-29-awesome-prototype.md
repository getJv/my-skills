# Design a bounded game mechanic prototype workflow

## Problem and scope

Design a focused workflow for an explicitly requested gameplay experiment: define a falsifiable player/mechanic question, smallest safe prototype, evaluation outcome and time/cost limit; reuse the current engine and project conventions; record actual playtest observations and whether to keep, revise or abandon the experiment. Keep experimental changes isolated in a user-authorized manner and preserve existing code, assets, saves and worktree changes. Do not force a BRIEF.md file, create a second game, or rewrite an existing project.

Acceptance: a sample jump-feel experiment declares the tested hypothesis, constraint, evidence and next decision; missing live playtest remains unverified; a task that asks to ship a production fix does not automatically invoke a throwaway prototype. Avoid overlap with game-jam planning, general implementation-handoff and game playtest.

## Implementation and verification

This is a design proposal only. The implementing agent should inspect the latest collection, source revision, relevant open/merged PRs and existing routing before editing. Locate the relevant skill in the current structure; do not prescribe a bundle layout. Keep direct invocation and single-agent fallback where applicable. Add positive, negative and ambiguous routing examples; run the repository catalog validator and relevant focused tests after implementation; report real live-harness coverage separately from static checks. Preserve user's changes and approval boundaries.

## Provenance

Concepts reviewed from [prototype-fast](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/skills/workflows/prototype-fast/SKILL.md) at immutable revision `07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1`. Upstream uses [Apache-2.0](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/LICENSE) and [NOTICE](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/07bce98d05ba2a91b191a1e5fc543d9ea53dc6d1/NOTICE); satisfy applicable license/notice and modified-file obligations before copying material. No upstream scripts, dependencies, hooks or assets are included in this proposal.
