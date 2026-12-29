# Pstack skill review

Date: 2026-12-17

## Purpose and source

The owner reviewed nine selected skills from [backnotprop/pstack](https://github.com/backnotprop/pstack/tree/51534cf6ba81c69ebb734fb66478adc4409b9a31) to decide which fit this collection. The review considered their purpose, overlap with existing skills, dependencies, and suitability for the owner's workflows. The [review index](index-review.md) records each decision and a pinned source link.

## Decisions

### Architect — rejected

Architect asks an agent to examine affected systems and sketch two designs before implementation. The review found the guidance brief and dependent on `arena` for larger or contested designs. The owner chose not to import it.

### Interrogate — rejected

Interrogate directs multiple reviewers to challenge a change and retain findings reproduced by execution. It depends on other pstack skills and reviewer configuration. The owner rejected it. Independent reviewers and reproduction remain ideas for a possible future discussion of `security-audit`; no change to that skill was requested. Risks that cannot be reproduced may still merit reporting as unverified.

### TDD — rejected

TDD focuses on a regression test that fails before a bug fix and passes afterward, when practical. The owner considered it overlapping with the existing issue and implementation workflows and chose not to import it.

### Blast radius — rejected

Blast radius examines indirect effects of a change and tests important safety assumptions. The review identified overlap with the existing PR and post-merge audits. The owner chose not to import it.

### TypeScript best practices — kept

The owner selected this skill for TypeScript work. It covers type modeling, validation at boundaries, exhaustiveness, and testing. Its examples and two referenced principles are included locally, with links adjusted for standalone use. The skill also instructs agents to consider project conventions and apply techniques proportionately. Some upstream guidance remains opinionated and should be assessed against each project. See [typescript-best-practices](../bundle-engineering/skills/typescript-best-practices/SKILL.md) and its license.

### Benchmark checklist — kept

The owner selected this skill to assess performance measurements and requested both Perf issue and Hillclimb playbooks inside it. The playbooks were adapted to work without poteto-mode or its specific agents. The checklist's repetition and uncertainty guidance was adjusted to fit the experiment and platform. See [benchmark-checklist](../bundle-engineering/skills/benchmark-checklist/SKILL.md), its [playbooks](../bundle-engineering/skills/benchmark-checklist/playbooks/), and its license.

### Why — rejected

Why asks an agent to investigate the recorded history behind a technical decision and distinguish evidence from inference. The owner decided not to import it after considering that an agent can perform this investigation when asked directly.

### Unslop — rejected

Unslop gives writing rules for reducing common AI patterns. The review found substantial overlap with the retained Humanizer skill. The owner chose not to import it. Ideas for improving Humanizer were discussed, but no changes were requested.

### Poteto mode — rejected

Poteto mode coordinates a broad set of principles, agents, skills, and task playbooks. Its workflow and autonomy assumptions would require a wider review. The owner chose not to import it. The two performance playbooks were separately adapted into benchmark-checklist as requested.

## Follow-up

The nine selected pstack skills have been reviewed. The seven rejected skills were not imported and should not be automatically re-reviewed or installed during future source comparisons. The two kept skills are local adaptations, so consult their pinned upstream sources before considering updates.
