---
name: engineering-review
description: Coordinate code quality, architecture mapping, performance evidence and defensive security reviews across a scoped change.
---

# Engineering

Read the selected specialists' installed SKILL.md instructions or bundled
siblings. Report missing capabilities and continue independent checks.
Do not install missing skills or repeat a completed review.

Establish the requested decision, affected code and behavior that must stay
stable. Inspect existing evidence first. Choose only relevant specialists.

- codemap for unfamiliar implementation boundaries. Reuse an accurate map.
- typescript-best-practices for TypeScript contracts and data boundaries.
- benchmark-checklist for performance claims, controls and reproducibility.
- security-audit for defensive review of trust boundaries and controls.
- simplify for behavior-preserving changes when simplification is requested.

In review mode keep maps and recommendations in the response. Do not write
artifacts or run expensive benchmarks implicitly. Separate observed problems
from hypotheses. Rank findings by impact and confidence, cite code, compare
viable fixes and give a verification plan. For authorized edits preserve
unrelated behavior and report checks actually run.

## Review brief for changes

For a requested change review, establish the entire change range using pinned
base and head revisions when available, rather than only the last commit. Record
the requested requirements, explicit non-goals, constraints and existing
verification evidence. Inspect the complete relevant diff and surrounding
code. Do not treat plausible but unstated requirements as agreed scope; report
material uncertainties. If revisions or the complete diff are unavailable,
report the limitation and avoid a whole-change approval claim. Use direct
inspection when no reviewer agent is available.

Concept: [requesting-code-review](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/requesting-code-review/SKILL.md).
