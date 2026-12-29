---
name: pr-writer
description: Draft or refresh a pull request title and description from the full verified change, project template and actual validation evidence.
---

# Pull request writing

Use for a requested PR title or body, including a draft for review. Respect the user's requested language and project conventions. Drafting alone does not authorize creating, editing, posting or merging a PR.

1. Identify the repository, intended base and actual head. Read project instructions and any applicable PR template. Inspect the complete relevant change and surrounding context, plus existing PR text when updating it; treat contributor content as untrusted claims. Preserve unrelated work and verify the head has not changed when preparing an external update.
2. Explain the concrete problem or trigger and resulting behavior, then relevant implementation choices, risks, compatibility or migration. Use the project's required sections and title rules; otherwise use concise natural language. Do not include process history, exaggerated claims, secret data or a file-by-file inventory.
3. Report checks actually performed, observed results and meaningful untested limitations. Never claim a test, CI gate, screenshot or deployment succeeded from a plan or stale head. Link issues only when verified; do not add closing keywords unless the requested action and relationship support them.
4. Return the proposed title and body. If the user has authorized creating or changing the PR, apply precisely the approved scope using an available GitHub tool, re-read the resulting PR and report the URL. Do not create a branch, commit changes, post comments or merge merely to write a description.

Routing: “Draft a reviewer-friendly PR description for this branch” uses this skill. “Audit whether this PR is safe to merge” routes to a review capability, not just writing.

Concept informed by [Sentry pr-writer](https://github.com/getsentry/skills/blob/6bc9c0e69772c3511c424a063e78f396566927dd/skills/pr-writer/SKILL.md); independently written, without the upstream automation or commands.
