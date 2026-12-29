# Assess selective Matt Pocock improvements to existing skills

## Purpose

The earlier Skill Analyzer bundle scan found useful components that may improve existing local skills without importing their complete upstream workflows. Assess the actual current implementations and decide separately whether each component should be merged, extracted as a conditional reference, deferred or skipped. The table records the initial hypotheses, not a blanket adoption decision.

## Candidate-to-target comparison

| Upstream candidate (pinned) | Local logical target(s) | Potential improvement and constraints |
|---|---|---|
| [retro](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/retro/SKILL.md) | `reflect-learnings` (former learning-focused reflect); respect the `reflect` router | Identify navigation friction, existing-but-unwired checks, deterministic rules vs judgment, excessive tool calls, no-op instructions and missing access to evidence. Keep reflect-learnings' evidence, durability and deduplication filters, scoped transcript discovery and approval. Do not create a second retrospective route unless there is demonstrated need. |
| [perfect-docs](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/in-progress/perfect-docs/SKILL.md) (beta) | `reflect-public-docs`, `docsmap`, `technical-writing` | Assess public API/CLI export coverage, examples verified against implementation, meaningful cross-links/redirect checks, a canonical place per fact and reader prerequisites. Reuse documentation inventory; respect audience, repo layout, existing conventions, and approved write scope. Avoid imposing the upstream documentation taxonomy or CI universally. |
| [code-review](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/code-review/SKILL.md) | `pr-audit`, possibly existing engineering review route when applicable | Assess distinct Standards and Spec conclusions, explicit immutable diff base, local/work-in-progress coverage when authorized, severity/confidence and evidence per finding. Preserve claim ledger, hostile-change and supply-chain gates; do not replace PR audit with a lighter review. Two fresh agents must not be mandatory; a single-agent sequential approach is acceptable. |
| [triage](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/triage/SKILL.md) | `iss-audit` | Assess resumable unanswered questions, readiness criteria, compact agent brief and known non-goals. Preserve current disposition categories, safe reproduction, trust boundaries, user approval for writes, and resolution through github-resolution. Do not run external PR/reporter commands or adopt upstream automatic closure/label behavior. |
| [pr](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/pr/SKILL.md) | `technical-writing` | Assess before/after evidence and risk, rollback and useful visuals where they substantively explain a change. Upstream [CREDITS](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/pr/CREDITS.md) identifies near-verbatim HumanLayer content; independently confirm license/attribution before any substantive copying, or express the general ideas in original wording. No publish by default. |
| [writing-for-agents](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/productivity/writing-for-agents/SKILL.md) | `skill-analyzer` or existing skill-authoring guidance | Improve conditional context pointers, progressive disclosure and checkable completion criteria. Keep guidance concise and opt-in; avoid Claude-only invocation assumptions, redundant rules or excessive index context. Do not turn assessment into an automatic authoring workflow. |
| [codebase-design](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/codebase-design/SKILL.md) | `simplify`, `codemap`, existing engineering review guidance | Assess deletion test, interface depth, seams/adapters, alternative designs and testability. Useful for architecture investigation in Go and TS. Preserve behavior-preserving simplify and mapping-only codemap; no reflexive refactors, changes to terminology, deletion of tests, or mandatory subagents. Keep architectural diagnostics advisory unless the user approves changes. |
| [setup-ts-deep-modules](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/in-progress/setup-ts-deep-modules/SKILL.md) (beta) | `typescript-best-practices`, optionally `configure-pnpm` when a project opts in | Assess optional module boundary enforcement using current project structure, public entry points and dependency-cycle checks. Read [upstream config](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/in-progress/setup-ts-deep-modules/dependency-cruiser.config.cjs): prose describes four rules but config contains five, excludes type-only cycles, and negative verification covers only one rule. Review all rules and failure cases independently. Do not install dependencies, change CI, lockfiles, or impose a fixed package layout by default. |

## Evaluation and execution plan

1. Refresh master and any subsequent reorganization. Locate each local name via its current frontmatter and router/manifests, especially reflect-learnings. Record source and target refs. Read relevant local supporting resources and dated decisions. Evaluate actual behavior rather than filename similarity.
2. Use skill-analyzer at review depth per candidate or extracted component. Compare capability gain, implementation quality, target fit, duplication, current safeguards, dependencies, context size and recurring cost. Apply its U/Q/A scoring and security/license checks. Preserve prior removed/rejected/quarantine decisions; do not restore improve-codebase-architecture, tdd, worktrees, or unrelated workflows by association.
3. For each row, produce a small record: observed local capability, upstream evidence, missing behavior, proposed addition or no-change recommendation, rationale, risks, tests, and source/target paths discovered in the current revision. **No change is a successful outcome when the existing implementation is equal or better.**
4. If a material improvement passes review and is approved, change only its logical target and the minimum necessary supporting references/tests. Prefer small conditional references over copying entire upstream skills. Preserve existing activation, approvals, security, language policy and editorial chain. Do not add a competing skill merely to house a few checks. Avoid duplicating the separate to-tickets and diagnosing-bugs proposals: diagnosing-bugs covers causal investigation and to-tickets covers backlog creation.
5. Validate each retained change with behavioral examples and relevant static/test checks; report any unresolved harness differences or external dependencies. If a proposed change becomes unnecessary due to concurrent work, skip it and explain why.

## Acceptance criteria

- [ ] All eight rows have independent pinned evidence, target mapping and a reasoned decision; actual U/Q/A and security/license gates are recorded for any proposed adoption.
- [ ] Reflect changes route durable learnings to reflect-learnings and preserve evidence/approval behavior, while documentation changes remain separated by audience.
- [ ] PR/issue audit improvements preserve stronger local safety checks, do not introduce implicit writes or unsafe reproduction, and distinguish missing evidence from confirmed findings.
- [ ] Architecture checks are advisory by default, protect test coverage and do not restore removed workflows.
- [ ] Any TypeScript boundary guidance is optional, package-manager neutral where possible and validated with positive and negative examples for every retained rule; no automatic package or CI changes.
- [ ] No mandatory new agents, context duplication, global tool installation or bundle reorganization.
- [ ] Review outcomes (including no-change) are traceable and all actual edits and checks are reported. Do not claim completion for untested behavior.

## Review order and decision record

Deliver eight independent decisions before proposing implementation. Keep
the review in the response unless a destination is approved.

1. Compare retro and perfect-docs against the existing Reflect and Writing
   routes. Show one missed case for each proposed addition.
2. Compare code-review and triage against the existing audit ledgers. Keep
   unanswered questions in the report. Leave causal investigation to the
   diagnostic workflow if available and backlog creation to explicit planning.
3. Review pr and writing-for-agents separately. Check authoring guidance in
   AGENTS.md and docs/conventions.md before expanding skill-analyzer.
4. Evaluate codebase-design and the experimental TypeScript rules last.
   Use engineering-review for architectural trade-offs. Keep codemap focused
   on mapping. Evaluate the five active configuration rules individually.

For each candidate record the pinned reference, local path and revision,
observed gap, smallest change, evidence, scores and confidence, license and
security disposition, decision and a regression example. Mark missing evidence
as unknown. Skip redundant additions. Obtain approval per retained change
before editing. Neither the planning nor the diagnostic proposal needs to
be installed for this assessment.

## Adoption and verification

Merging this document records a proposal only. It authorizes no installation,
publication or implementation. The review baseline includes
[governance PR #6](https://github.com/getJv/my-skills/pull/6).
Refresh master before implementation. Follow [agent instructions](../../AGENTS.md),
[conventions](../conventions.md) and [security policy](../../SECURITY.md).
Preserve current bundles, direct invocations, editorial review and prior
[review decisions](../index-review.md).

- Before adoption, use `skill-analyzer` on the pinned sources. Assess utility,
  quality and adoption value separately, including dependencies, security,
  provenance and license. Never run candidate scripts. Preserve attribution
  and the [MIT notice](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/LICENSE)
  for substantial reuse. Resolve third-party rights separately.
- After owner approval, implement on a separate branch. Update only affected
  manifests, guides and routing examples. Record adoption in a dated review
  and the index. Follow the [script review process](../../scripts/README.md)
  for executable changes.
- Run `python3 -I scripts/validate-catalog.py` in a trusted checkout. Report
  checks actually run, missing evidence and untested harnesses separately.
  Preserve a single-agent path and avoid implicit installation.
