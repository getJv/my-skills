# Working on my-skills

This repository curates reusable agent instructions. Keep repository maintenance
separate from invoking an installed skill. Start with the relevant bundle
manifest, its README and any nested AGENTS.md. Read docs/architecture.md for
discovery and docs/conventions.md before changing the collection.

## Changes

1. Confirm the target revision, scope and existing changes. Preserve unrelated work.
2. Check docs/index-review.md before considering imports. Use skill-analyzer
   for external material and skill-maintainer for this collection. Preserve
   pinned sources, attribution, licenses, quarantine and prior decisions.
3. Edit the smallest relevant specialist or router. Update manifests, references,
   examples and installation guidance when moving a path. Avoid duplicate
   skill names or repeated editorial stages.
4. For script changes review SECURITY.md, docs/script-registry.md and
   scripts/README.md. Inspect source and downstream commands before recording
   a digest. Never execute candidates to discover their behavior.
5. In a trusted checkout run `python3 -I scripts/validate-catalog.py` after
   changing manifests, skills or scripts. Review validator changes first.
   Check routing examples and affected links. Report skipped checks and why.
6. Summarize changed paths, access changes, migration needs and actual results.
   Keep publishing, installing hooks and merging within explicit authorization.

Write repository documentation in English by default. Never include secrets,
private filesystem paths or raw sensitive scan output in reports.
