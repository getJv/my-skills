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
