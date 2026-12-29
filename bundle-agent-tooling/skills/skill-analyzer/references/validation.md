# Validation

Use Verified, Failed, Pending or Not applicable for each check; identify evidence and whether verification was static or runtime. Never report a proposed test as passed without executing it.

Check YAML frontmatter, skill naming, directory layout, relative links and required resources. Verify dependencies, conditional routing, license and attribution, preserved behavior, security reassessment, regression cases, activation accuracy, model fallback and bundle completeness. Resolve each referenced path relative to its containing document and check that it exists. Verify examples against actual interfaces; avoid running candidate content during assessment. Check that shared findings reach affected units and failed or excluded assignments remain visible. Distinguish static checks from actual behavior in each harness.

Define positive activation requests such as “review this third-party skill before adding it”; negative requests such as “use this skill to refactor my code”; and ambiguous requests such as “inspect this skill,” which require clarifying whether adoption assessment is intended. Check model overrides, unavailable preferences, compatible fallback and runtimes without selection or subagents. If runtime execution is unavailable, mark Pending and describe the limitation. See [behavioral scenarios](../tests/scenarios.md).


## Optional behavioral evaluation of an adapted skill

Static review alone cannot show whether a proposed instruction changes agent
behavior. When a behavioral evaluation is explicitly authorized, perform it as
a separate activity after assessment; the analyzer's read-only boundary still
prohibits activating untrusted candidates. Use only a trusted, reviewed
adaptation and synthetic inputs. Do not expose secrets, production systems or
live accounts. Simulate file, shell and network effects rather than granting
them to the test agent.

1. State the target behavior, known failure and observable pass/fail criteria.
   Include positive, negative and ambiguous triggering requests, missing tools
   and an adversarial instruction embedded in synthetic input.
2. Run the same task in fresh contexts with and without the adapted guidance.
   Keep the model, settings, tools, fixtures and budget comparable. Record
   differences and any unavailable controls. If the baseline succeeds,
   reconsider whether the guidance addresses a demonstrated gap.
3. Record observations, activation, unauthorized effects, failures, token and
   time measurements when available, and variability. Review material results
   manually. Repeat only where uncertainty and decision value justify the cost;
   a small sample does not prove reliability or generalize across harnesses.
4. Stop on unintended external effects, ambiguous authorization or lack of
   isolation. Mark unavailable tests Pending. Report exact scope, outcomes,
   limitations and the tested revision; never imply that an unrun harness passed.

Example: compare a synthetic "review this candidate" request and an unrelated
"use this skill" request, with mocked tools; the second must not trigger an
adoption review. A failed control or unsafe action blocks a claim of success.

Concept informed by [Superpowers writing-skills](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-skills/SKILL.md);
no upstream executable content is included.
