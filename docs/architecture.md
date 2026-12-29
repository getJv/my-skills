# Collection architecture

Catalog v2 lists bundles and standalone skills. Each bundle manifest names
direct children of skills/, one optional entrypoint (null means direct
selection), required bundle dependencies and optional dependencies. Required
dependencies are included in profiles and checked for cycles. Optional links
can be reciprocal and never cause automatic installation.

Each skill has one owner. SKILL.md frontmatter supplies its canonical name
and description. capabilities.yaml supplies concise use/avoid guidance,
access notes and skill-level relations. Required relations are profile
prerequisites. Delegates are coordinator routes selected only as needed.
Optional relations are useful when available; related relations are discovery
hints. Required and delegation cycles are invalid. No relation grants
authorization or implies that every specialist should run.

The standalone skill-hub reads its generated compact capability index and
the curated workflow examples. Native discovery remains the first choice
when the runtime supports it. A Hub-only deployment needs a trusted accessible
checkout to read specialists, and cannot assume native activation works.
Profiles select bundles and individual skills, resolve required dependencies
and allow exclusions that do not break prerequisites. Every profile includes
the Hub. Install only direct directories in the generated index; the
Humanizer package is preserved intact under vendor/humanizer; only its verified
portable prompt and companion metadata are exposed in the writing bundle. The
validator rejects drift between the portable copy and vendor package.

The same source data generates the Hub index, machine-readable install index
and human handbook. Provenance metadata generates the attribution ledger. The validator checks manifest structure, skill ownership,
relations, profile closure, provenance coverage, retained notice paths,
script access records and SHA-256 digests. CI
rejects stale generated files. The generator writes only those four outputs.
The installer previews by default and changes only recognized links in the
specified destination when asked to apply.

Agent Tooling separates external candidate assessment (skill-analyzer) from
collection maintenance (skill-maintainer). Core owns generic planning and
continuity. Writing owns shared editorial specialists. Project Setup owns
configuration of release automation; GitHub owns release readiness, with
publication still governed by the consuming project and user authorization.

See [conventions](conventions.md), [maintenance](../AGENTS.md),
[script policy](../SECURITY.md) and [installation](installation.md).
