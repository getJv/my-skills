# Bundle review

The first operation is repository mapping. Identify the root and immutable revision; directory URL subpaths; independent skills, nested collections and plugin manifests; supporting and shared resources, scripts, configuration, licenses, fixtures and examples; deprecated, archived, mirrored and generated packages. Do not assume every `SKILL.md` is independent. Use repository-relative paths and stable review IDs derived from revision and path. Compare actual content, layout and provenance to identify mirrors; matching names alone never establish identity. Keep separate paths and report mirror relationships.

Map required, optional, conditional, external, unresolved and circular dependencies. Record shared resources and propagate applicable findings to each dependent. Inspect previous review decisions before assigning work; exclude previously rejected and removed skills unless explicitly requested, while keeping them visible. Pin all assignments to the same revision; if unavailable or inconsistent, stop claims of complete review and report the gap.

After mapping: (1) prepare independent review units, (2) distribute assignments, (3) collect assessments, (4) reconcile shared findings, (5) compare candidates with each other, (6) compare with the target, (7) identify consolidation, (8) determine dependencies and implementation order, and (9) report. Include excluded and incomplete units in the inventory. Do not call the bundle fully reviewed while work remains incomplete. Scan mode provides triage rather than full individual reports.

## Static inventory

Run `python3 bundle-agent-tooling/skills/skill-analyzer/scripts/inventory.py <candidate-directory>` from this repository, or add `--json`. The utility requires Python 3 and only its standard library. It accepts a readable directory, needs read and directory traversal permissions, and reads no network resources. It does not write candidate files; reading may update filesystem access times. It excludes version-control internals (`.git`, `.hg`, `.svn`) intentionally. It does not follow symlinks or read special files. Paths are relative to the supplied directory, which is the inventory root; run at repository root for repository-relative paths. Counts and reference indicators are observations, not security verdicts. Raw file contents, URLs and reference targets are not printed. Filenames themselves remain visible and may contain sensitive text.

Default bounds are 20,000 entries, depth 32, 1 MiB per file and 32 MiB total; `--max-entries`, `--max-depth`, `--max-file-bytes` and `--max-total-bytes` lower or raise positive bounds. Oversized directory listings are skipped to keep both traversal and output deterministic. Truncation, unreadable files, invalid UTF-8 and skipped special files are limitations; exit 0 means no inspection limitation, 2 means incomplete inspection, and 1 means invalid input or operational failure. Counts of bytes describe file sizes; lines and indicators cover only inspected bytes and may be partial. A binary observation is heuristic. The tool does not inspect archive contents. Check limits before drawing conclusions.

Representative JSON for an empty directory:

```json
{"schema_version": 1, "candidate": ".", "inventory_complete": true, "summary": {"directories": 0, "files": 0, "symlinks": 0, "special": 0, "bytes": 0, "lines": 0, "inspected_bytes": 0}, "files": [], "observations": {"skills": [], "excluded_vcs_directories": 0}, "limitations": []}
```
