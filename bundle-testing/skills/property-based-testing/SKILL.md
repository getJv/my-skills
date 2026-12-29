---
name: property-based-testing
description: Design, review, or implement bounded property-based tests for input domains, transformations and invariants when the user requests or the code warrants it.
---

# Property-based testing

Use for a requested property test or when a meaningful input-domain invariant
improves a test task. Use ordinary example tests when they are sufficient. Do not
install a library or run a costly campaign just because this skill is available.

1. Inspect actual behavior, requirements, existing test framework, language,
   generators and constraints. Identify the input domain and invalid cases.
2. Select an independently meaningful property: a preserved invariant, a
   serialization round trip with normalization when relevant, idempotence, or
   agreement with an independent reference. State assumptions and tolerances.
   Avoid simply restating the implementation or asserting only that it runs.
3. Design generators for representative and boundary cases, including empty,
   large and malformed inputs where valid. Restrict generation deliberately;
   check that filters do not discard almost every case. Use reproducible seeds,
   bounded runs and shrinkable counterexamples where the tool supports them.
4. Implement only within the authorized scope, preserving existing conventions.
   Use project-owned, trusted tools; if dependencies or execution are unavailable,
   provide the proposed test and mark it unverified. Report exact checks, seed or
   counterexample when available, and distinguish a flawed property from a bug.

Routing: “Test our parser across many valid and malformed inputs” fits. “Check a
button opens a menu” ordinarily belongs in the existing UI test workflow.

Concept: [Trail of Bits property testing](https://github.com/trailofbits/skills/tree/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/property-based-testing).
