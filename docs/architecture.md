# Collection architecture

The root catalog lists bundles. Each bundle.yaml names direct children of
skills/, one optional entrypoint (null for direct selection), dependencies
and optional_dependencies. Both dependency types are checked for missing
targets and cycles. They document composition for maintainers. Harnesses
discover individual SKILL.md files through their configured paths.

A router chooses specialists based on evidence, preserves the user's scope
and combines results. A specialist remains directly usable. Shared capabilities
have one owner. For example, Reflect selects project or public documentation,
technical-writing drafts it and editorial-review coordinates applicable stages
once per draft. No router grants permissions to another skill.

Agent Tooling separates assessment of external candidates (skill-analyzer)
from internal maintenance (skill-maintainer). The catalog validator checks
structure and script records independently of the model. The registry includes
quarantined code for visibility only. It never makes quarantine discoverable
through the catalog. Install direct children only, excluding nested vendor
mirrors such as the Humanizer CLI copy.

See [conventions](conventions.md), [script policy](../SECURITY.md) and
[installation](../README.md#install-the-bundles).
