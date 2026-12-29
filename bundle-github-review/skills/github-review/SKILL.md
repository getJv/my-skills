---
name: github-review
description: Route GitHub issue, open PR and post-merge audits. Use when reviewing tickets or changes across their lifecycle.
---

# GitHub Review

Read the selected specialists' installed SKILL.md instructions or bundled
siblings. Report missing capabilities and continue independent checks.
Do not install missing skills or repeat a completed review.

Resolve repository, item type, state and revision before routing. For mixed
requests group items by state and preserve their IDs. If evidence is missing,
report the gap instead of guessing the state.

- Open issue or pre-implementation claim → iss-audit.
- Open PR → pr-audit against the verified base and head.
- Merged PRs → pr-post-audit on the combined default branch. For closed,
  unmerged work, report the disposition and ask what needs investigation.
- For a security-sensitive diff, consult security-audit when available.

Return evidence, severity, verification gaps and proposed actions per item.
An audit is read-only. Never infer permission to post, push, close or merge.
Use github-resolution only for explicitly approved issue or PR findings and
actions. Recheck state first and stop if the approved revision has changed.
If its workflow would exceed authorization, return the remaining steps.
