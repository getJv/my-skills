# Validation

Use Verified, Failed, Pending or Not applicable for each check; identify evidence and whether verification was static or runtime. Never report a proposed test as passed without executing it.

Check YAML frontmatter, skill naming, directory layout, relative links and required resources. Verify dependencies, conditional routing, license and attribution, preserved behavior, security reassessment, regression cases, activation accuracy, model fallback and bundle completeness. Resolve each referenced path relative to its containing document and check that it exists. Verify examples against actual interfaces; avoid running candidate content during assessment. Check that shared findings reach affected units and failed or excluded assignments remain visible. Distinguish static checks from actual behavior in each harness.

Define positive activation requests such as “review this third-party skill before adding it”; negative requests such as “use this skill to refactor my code”; and ambiguous requests such as “inspect this skill,” which require clarifying whether adoption assessment is intended. Check model overrides, unavailable preferences, compatible fallback and runtimes without selection or subagents. If runtime execution is unavailable, mark Pending and describe the limitation. See [behavioral scenarios](../tests/scenarios.md).
