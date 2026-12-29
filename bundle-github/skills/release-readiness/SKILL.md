---
name: release-readiness
description: Assess whether a proposed project release is ready, verify its exact candidate SHA and release checks, and identify its approved publication procedure without publishing.
---

# Release readiness

Use before a requested release or to investigate a blocked release. Scope the
repository, target version, candidate SHA and actual branching/versioning
strategy. Inspect project instructions, automation, existing tags, pending
release PRs, changelog and artifact contracts. Identify the required checks
for that exact SHA, distinguish pending, failed and unavailable evidence, and
inspect accumulated changes for compatibility, migration and rollback risks.

Reuse trusted audit evidence only for the applicable change range. If material
changes are not covered, recommend a focused pr-post-audit. Check that release
manager outputs and artifact publishing agree, including per-module tags,
checksums and private-source/public-artifact boundaries where relevant.
Classify likely version impact against the project's stated version rules.

Return READY, BLOCKED or INSUFFICIENT_EVIDENCE, with candidate SHA, version,
check evidence, blockers, remaining actions and the project's documented
publication procedure. For configuration work use release-automation instead.
Do not merge, rebase, change version files, trigger workflows, tag, push,
publish, deploy or change permissions during readiness review. If asked to
publish, follow the project's authorized release procedure after readiness
checks; never infer authorization from a readiness result.

Adapted from [release](https://github.com/akitaonrails/my-skills/blob/2cc5a4fca85cfb52cd8eeb7331e81aa42085faf9/release/SKILL.md).
