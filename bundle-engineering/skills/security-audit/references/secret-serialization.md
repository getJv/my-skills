# Secret-bearing object serialization

For each in-scope credential holder, identify its fields and trace real callers through display/representation, structured conversion, JSON and inspection APIs to logs, tracing, errors, caches, exports or responses. A holder alone or a potential sink alone is a lead, not a confirmed leak. Record reachability, attacker visibility, effective redaction, scope and missing evidence; never print real credentials.

- Check nested containers and reflection, framework-generated dumps and error paths. A representation flag that hides a field from a string representation does not necessarily remove it from dictionary, JSON or other serialization. Verify the actual library/version behavior instead of assuming equivalence.
- Check whether redaction occurs before each sink, including error and retry paths. Test only with inert synthetic values in a trusted, isolated environment, and verify both that secrets are absent and legitimate fields remain useful.
- Report holder-only or sink-only uncertainty honestly and avoid claiming data exposure without the complete path.

Inspired by [Sentry secret-serialization](https://github.com/getsentry/skills/blob/6bc9c0e69772c3511c424a063e78f396566927dd/skills/secret-serialization/SKILL.md); independently written guidance, no upstream scripts or examples imported.
