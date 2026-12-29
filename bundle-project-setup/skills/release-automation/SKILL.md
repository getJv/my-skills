---
name: release-automation
description: Coordinate Release Please versioning and optional GoReleaser artifacts for GitHub Actions.
---

# Release Automation

Read the selected specialists' installed SKILL.md instructions or bundled
siblings. Report missing capabilities and continue independent checks.
Do not install missing skills or repeat a completed review.

Inspect existing workflows, release configuration, module roots and artifact
destinations. Determine whether versioning, binary distribution or both are
requested. Preserve the single-package default unless multi-module support
is requested. Keep private source and public distribution boundaries explicit.

1. Use configure-release-please for versioning, tags, release PRs and notes.
2. For Go CLI artifacts use configure-goreleaser with verified release outputs.
   When both are requested configure versioning first. If artifacts alone
   lack a compatible workflow, report the prerequisite before adding one.

Review requests stay read-only. Validate approved changes locally using the
specialists' applicable checks. Report permissions, variable and secret names
without values. Never trigger workflows, tag or publish from a setup request.
