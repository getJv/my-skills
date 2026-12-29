# Trigger and skill evaluation

For a materially changed skill, inspect the stated scope and adjacent specialists. Define a small set of realistic positive, negative and ambiguous requests; include close neighbors, explicit user overrides, missing inputs and an out-of-scope example. Record the expected selected skill or abstention and the reason, then compare it with the description and routing instructions. A static judgment is not evidence that a harness actually selected the skill.

When behavioral evaluation is explicitly authorized and safe, use trusted reviewed revisions and synthetic inputs. Compare comparable baseline and candidate runs with a bounded budget. Keep some realistic cases out of authoring where practical; document overlaps, settings, model, observed routing, sample size and uncertainty. Check for both unwanted activation and missed useful activation. A few examples are not a reliability guarantee. No external API calls, user-data exposure, automatic subagent invocation, installs or untrusted execution are authorized by this reference.

For external candidates, keep skill-analyzer's assessment boundary and its [behavioral evaluation](../../skill-analyzer/references/validation.md); do not activate untrusted candidates. Resolve overlapping ownership with the existing collection before suggesting a new skill.

Concept informed by [Sentry skill-writer](https://github.com/getsentry/skills/blob/6bc9c0e69772c3511c424a063e78f396566927dd/skills/skill-writer/SKILL.md); no upstream executable code copied.
