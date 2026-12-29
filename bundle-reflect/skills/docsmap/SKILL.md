---
name: docsmap
description: Discover project documentation, map reader purpose and feature coverage to relevant code, and locate destinations or overlap. Use when asked to map or maintain documentation coverage.
disable-model-invocation: true
---

# Docs map

Help an agent find the right existing document for a reader need and the implementation areas it covers. This map concerns documentation coverage, audience, and destination. `codemap` remains responsible for implementation structure and relationships.

## Discover

Start with existing documentation indexes and the relevant document paths. Inspect the repository's Markdown and other clearly user-facing or contributor-facing docs only as needed. For each relevant document, identify:

- Path.
- Intended audience.
- Purpose or reader task.
- Meaningful features, workflows, interfaces, or responsibilities it covers.
- Related code entry points or components, verified in the current repository.

Map features and tasks, not every code file. Note equivalent or overlapping reader coverage and the best existing destination for a proposed change. Treat existing codemap artifacts as optional leads, then verify paths and symbols. Do not run codemap or migrate its state unless repository mapping is explicitly requested. Do not make a map a required dependency of documentation impact analysis.

## Maintain

Revalidate a mapping when its document, feature, or code component is affected. Check that mapped paths and symbols exist and that the document still covers the stated reader task. Repository timestamps alone do not prove accuracy. Report stale, missing, or overlapping mappings with evidence.

Reuse an existing index when it answers these questions. If repeated lookup or unclear ownership makes an index useful and none exists, propose a small Markdown index with only meaningful coverage entries. Do not create one without user approval. Do not add a directory, script, database, hash state, or entry per source file. Do not rescan unrelated documentation when affected paths are already known.

## Output

For an ad hoc request, return a concise mapping or destination recommendation without writing files. For an approved index update, edit only relevant entries, preserve repository conventions, and verify paths and code references against the current tree. State any mapping whose relationship remains uncertain.

## Invocation examples

- `$docsmap map the existing docs for the authentication workflow`
- `$docsmap find the right documentation destination for the new export option`

Use the corresponding `/docsmap` command in Antigravity.
