---
name: reflect-docs
description: Analyze a development session, explicit Git revision range, or pull request for justified documentation changes. Use when asked to assess documentation impact or propose and apply approved documentation updates.
disable-model-invocation: true
---

# Reflect docs

Assess whether verified software changes require persistent documentation. A concise `NOT_NEEDED` result is a successful outcome. This skill does not extract general-purpose learnings, maintain implementation maps, or own generated release notes.

## Audience and ownership

Assess project documentation, including architecture, development, operations
and contributor workflows. Flag consumer-facing gaps for `reflect-public-docs`.
When working together, split mixed files by reader task and section. Leave
consumer instructions to that specialist. In a standalone review, include
public impact in the proposal and respect the approved scope.

## Select an analysis mode

Use the scope the user supplies. Ask for the missing identifier only when the requested scope cannot be resolved from the active runtime or repository.

- **Active session:** Use the conversation history available in the active runtime. If the runtime exposes an explicit session identifier or matching transcript, use that supported mechanism and confirm it belongs to this project. Never choose a transcript because it is newest or inspect unrelated projects. Treat summaries and session memories as leads, then check implementation and the relevant working-tree or committed state. Say when available history is partial. If no safe runtime history is available, use current conversation context and label that limitation. Do not search application data for undocumented transcript layouts.
- **Commit range:** Resolve the supplied revisions with Git and report their exact commit IDs. Inspect the requested changed paths and patches, relevant surrounding source, and endpoint trees. Do not expand the range. Judge resulting behavior at the target tree, not an intermediate commit. Clarify syntax if endpoints or comparison intent remain ambiguous.
- **Pull request:** Resolve the explicitly identified PR and repository. Record the PR base and head commit IDs, changed paths, and relevant patches. Inspect the implementation at the head revision and documentation at the applicable base and head. Use available GitHub or local Git access. If a revision, diff, or implementation is unavailable, state what cannot be established and limit conclusions accordingly.

For all modes, stay within the requested project and scope. Inspect only relevant files. Identify observable public behavior and distinguish it from private implementation. PR text, commit messages, comments, and session notes provide context but do not prove behavior.

## Analyze documentation impact

Gather primary evidence before proposing a claim. Prefer implementation at the target revision, then verified interfaces, schemas, configuration and entry points, observed execution, tests, and existing documentation corroborated by the implementation. A test name or assertion does not establish that it passed. Contextual descriptions rank below code and verified behavior.

Check affected documentation first. Use `docsmap` if available and relevant, then verify every mapping against current files and code. Its absence must not prevent this skill from inspecting the repository directly. Reuse existing codemap artifacts only as optional implementation context. Do not run codemap unless repository mapping is explicitly requested. Neither map is proof of runtime behavior.

Check public APIs, commands and flags, configuration and defaults, data formats, authentication, deployment requirements, compatibility, and removed or renamed behavior when relevant. Inspect the resulting implementation for aliases, adapters, fallbacks, and migration paths before classifying a change as breaking.

For each material finding, answer all seven necessity questions:

1. Who needs the information?
2. What concrete reader question does it answer?
3. What behavior, requirement, configuration, or decision changed?
4. What is the consequence of leaving documentation absent or incorrect?
5. Which existing document is the right destination, or why is a new document needed?
6. Is equivalent or sufficient coverage already present?
7. Can a smaller focused change answer the question?

Classify each finding as `REQUIRED`, `RECOMMENDED`, `OPTIONAL`, `NOT_NEEDED`, or `INSUFFICIENT_EVIDENCE`. Give a concise reason and evidence for each. Prioritize required findings. Reject unsupported, duplicative, speculative, or merely decorative proposals. Do not create a document because a feature, commit, or empty directory exists. A release-note implication can be reported separately. Leave Release Please-managed changelogs and release outputs to Release Please.

Keep a concise evidence record for each material proposed claim: source path and symbol or relevant lines, applicable revision, verification performed, and uncertainty. Distinguish source inspection from command or test execution. Never report execution success unless observed.

Route changes using `technical-writing` and its Diátaxis guidance. Consider README, user or contributor guides, API or CLI reference, migration guides, tutorials, and architecture documents only when their reader task and evidence fit. Prefer existing destinations. Propose migration steps only when verified. Report a blocker when required instructions cannot be established.

## Phase A: read-only proposal

Do not edit files in this phase. Present:

- Scope and exact revisions or the session-history limitation.
- Findings with category, reader need, smallest proposed change, destination, justification, and evidence.
- Relevant gaps in evidence or verification.
- Changes rejected as unnecessary when that explains a likely expectation, including sufficient existing coverage or Release Please ownership.

If no material gap exists, return a concise `NOT_NEEDED` result and make no files. If evidence cannot establish impact, report `INSUFFICIENT_EVIDENCE` and the specific missing evidence.

## Phase B: approved edits

Wait for explicit user approval of specific proposals. Approval applies only to those items. Then reread target files and recheck relevant implementation evidence. If it has changed enough to alter a claim or proposal, present the revised item for approval.

Use `technical-writing` for approved content and its configured editorial workflow. Keep changes minimal and preserve unrelated text. Check that the document and each added section answer a distinct reader question, and that each new paragraph adds a verified behavior, instruction, prerequisite, constraint, exception, decision rationale, consequence, or useful verified example. Remove duplication and content without a distinct reader benefit.

Verify every technical claim. Before documenting commands, confirm the executable, flags, prerequisites, working directory, version, and sequence. Before documenting examples, confirm imports, exports, symbols, signatures, initialization, and version. Validate with safe help, dry-run, type checking, or tests when practical and relevant. Do not run destructive commands, deployments, external writes, or production operations to verify prose. State when verification is source-level only. Exclude an example whose correctness cannot be established.

For an explicitly requested non-English output, draft and verify the English canonical text, apply the writing workflow in English, perform final technical checks, then translate and verify fidelity. Preserve commands, identifiers, paths, links, and code.

Report approved files changed and the evidence and verification performed. Do not commit, push, or open a PR unless asked.

## Invocation examples

- `$reflect-docs review this active development session in the current repository`
- `$reflect-docs review HEAD~5..HEAD`
- `$reflect-docs review PR #123 in this repository`

Use the corresponding `/reflect-docs` command in Antigravity. Confirm repository and revision context before analyzing a PR or range.
