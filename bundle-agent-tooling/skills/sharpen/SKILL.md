---
name: sharpen
description: Use when the user explicitly requests a deeper, more technically rigorous version of an existing task or prompt without expanding its scope.
disable-model-invocation: true
---

# Sharpen

Improve the technical depth, precision, and verifiability of a task without expanding its scope.

This skill is platform-independent and can be used with Codex, Antigravity, or any compatible agent.

## Instructions

Before rewriting the user's prompt, analyze four questions:

1. **Professional standards**
   What would a top professional in this field do that the user has not explicitly requested?

2. **Primary evidence**
   What raw data, source code, specifications, logs, or other primary materials should be examined instead of relying on summaries or assumptions?

3. **Methods and tools**
   Which specific techniques, methods, and tools would produce a more reliable result?

4. **Independent verification**
   What objective evidence, independent of the agent's own assessment, would demonstrate that the result is correct?

## Rewrite

Rewrite the user's prompt incorporating these findings.

Preserve:

- The original objective.
- All explicit requirements and constraints.
- Previously established architectural decisions.
- The intended scope and deliverables.

Increase technical rigor, not project size.

The rewritten prompt should:

- Prefer primary sources over assumptions.
- Include objective verification criteria.
- Require experiments or small prototypes when they can resolve technical uncertainty.
- Require recommendations to be supported by observed results.
- Leave product decisions and subjective preferences to the user.
- Avoid introducing unnecessary frameworks, dependencies, or complexity.

## Ambiguous design requests

When a design choice is genuinely unresolved, identify the relevant evidence
that the eventual implementing agent should inspect, the goal, constraints and
non-goals. State the smallest consequential open decision and its tradeoffs;
leave it to the user rather than choosing a product preference. Suggest a
bounded experiment in the rewritten prompt only if it can resolve that
uncertainty. Keep this skill's rewrite-only boundary; do not inspect or run the
experiment on behalf of the task.

Concept: [brainstorming](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md).

## Reference preservation

Preserve all user-provided references exactly as supplied,
including image tags, image URLs, file paths, attachments,
links, and resource identifiers.

Do not remove, summarize, replace, or reformat references
when rewriting a prompt.

Treat referenced images and files as primary evidence
for the task, not optional context.

## Execution boundaries

- Do not execute the rewritten task.
- Do not modify project files.
- Do not start subagents.
- Do not run experiments or prototypes.
- Do not expand the scope.
- Do not introduce new requirements unrelated to the original objective.
- Do not invoke other skills automatically.

Only analyze and rewrite the prompt.

## Output

Return:

1. **Technical improvements**
   A concise explanation of the most important improvements.

2. **Sharpened prompt**
   The complete rewritten prompt, ready to copy and execute.

3. **Open decisions**
   Only decisions that genuinely require user input.

Do not ask clarifying questions when reasonable assumptions allow the prompt to be improved without changing its intent.

## Attribution

Adapted from [pstack](https://github.com/backnotprop/pstack) at commit `b5041504c48fc9b357237d79e1fb6ebcbfe277ce`. See [LICENSE](LICENSE).
