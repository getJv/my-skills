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
5. For every active skill addition, removal, rename, move or behavior change,
   update catalog.yaml, its bundle.yaml, capabilities.yaml and relevant
   profiles as applicable. Update provenance.yaml for every source or skill
   inventory change; record pinned revisions, the adaptation type, license
   evidence and retained notices. Read ATTRIBUTIONS.md and never guess legal
   permission or label inherited material as local. Put required notices in
   the installable skill directory. Update README acknowledgments for new
   sources. Keep one owner; required relations are prerequisites,
   delegates are selected routes, and optional/related links are hints. Update
   skill-hub/references/workflows.md when routing or access changes. Keep
   metadata consistent with the actual SKILL.md, including explicit activation
   and access constraints. Never add a candidate to the active index before review.
   Keep the complete Humanizer package in vendor/humanizer. For updates follow
   its AGENTS.md and synchronize SKILL.md, LICENSE and agents/openai.yaml to the
   portable bundle-writing/skills/humanizer directory. Validate both mirrors.
6. In a trusted checkout review modifications to the validator and script
   registry, then run these commands from the repository root with PyYAML:

   ```sh
   python3 -I scripts/validate-catalog.py --generate
   python3 -I scripts/validate-catalog.py
   python3 -I scripts/test-catalog.py
   ```

   Commit the generated capability index, install index, handbook and attribution ledger together
   with their source changes. Do not hand-edit generated files or refresh script
   hashes without review. Check relevant positive and negative routing examples,
   links, profile migration and actual native discovery if a harness is available.
   Report skipped checks and why. CI rejects stale indexes.

7. Summarize changed paths, access changes, migration needs and actual results.
   Keep publishing, installing hooks and merging within explicit authorization.

Write repository documentation in English by default. Never include secrets,
private filesystem paths or raw sensitive scan output in reports.
