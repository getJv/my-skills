---
name: skill-hub
description: Discover the best available skills and compatible workflows for a task. Use when asked which skill to use, when capability ownership is unclear, or when asked to find a skill in this collection.
---

# Skill hub

Read [capabilities](references/capabilities.md) for the compact catalog and
[workflows](references/workflows.md) for common tasks and routing examples.
The catalog records this collection, not the active runtime's inventory.

1. Identify the task, desired output, authorization and constraints. If the
   user explicitly chose a skill, honor that choice and consult it directly.
2. Search the catalog by intent and use/avoid conditions. Select a single
   primary skill or a coordinator for a genuinely mixed request. Add only
   specialists needed for the actual scope; related skills are suggestions.
3. Check availability through the runtime's native discovery. Use installed
   SKILL.md instructions first. If a trusted local checkout is accessible,
   resolve repository-relative paths from that checkout (or the resolved
   location of this linked skill). Verify the exact skill name and path
   before reading. If the runtime requires native activation, use that
   mechanism. Never assume a copied Hub includes specialist files.
4. Read only selected instructions and required resources. Explicit-only
   specialists require an explicit user request for their capability or
   an authorized coordinator route. Never override specialist constraints,
   runtime permissions or the user's scope. Do not install, download,
   execute scripts or call external providers just to discover skills.
5. If a capability is unavailable, report it and use a safe direct fallback
   when possible. For a profile that intentionally excludes a capability, do not bypass that
   exclusion. In an explicitly chosen hub-only workflow, read selected files
   from an accessible trusted checkout for the authorized task when the runtime
   permits it; otherwise recommend native installation.
   When asked only for recommendations, report the primary skill, conditional
   complements, why they fit and availability without performing the task.
6. In an execution request, follow the selected instructions once. Share
   evidence across routes, avoid recursion and duplicate editorial stages,
   and report what was actually used when useful.

For maintenance of this collection use skill-maintainer and the repository's
AGENTS.md. Do not edit generated index files manually.
