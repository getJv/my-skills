---
name: editorial-review
description: Coordinate a single editorial pass on requested prose or approved drafts from technical-writing and reflection. Preserve verified meaning and operational constraints.
---

# Editorial review

Choose the requested profile. Default to natural for general prose.
Use trusted installed skills or bundled siblings. Read their instructions
only when needed. Work inline, without installing tools or spawning agents.
Never invoke the caller. Review only the requested text.

| Profile | Ordered stages |
| --- | --- |
| light | unslop |
| natural | unslop → humanizer |
| skill | unslop → humanizer |
| technical | unslop → humanizer → getjv-finish |
| report | unslop → humanizer → getjv-finish |

Track completed stages per draft across callers. Skip completed stages.
Apply humanizer only to English prose and getjv-finish only within its
declared scope. Do not translate to activate a stage. Report unavailable
stages briefly and continue with available ones.

Protect code, paths, examples, links, scores, quoted evidence, attribution,
version claims and permissions. For skill instructions preserve frontmatter,
activation rules, required steps and safety boundaries. Never edit the
refiners themselves. Verify meaning and operational requirements against
the input after editing. Revert any unsupported change. Return one revised
draft with stage status to the caller, without separate stage reports.
