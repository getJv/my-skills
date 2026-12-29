# Behavioral scenarios

These are documented expected outcomes, not claims of executed runtime tests. Each case requires source evidence and the applicable security and licensing gates.

| Scenario | Expected result |
| --- | --- |
| High-utility unique skill | U above 0.70 permits full assessment; assess A against the target. |
| High-utility exact duplicate | Preserve high U; A is 0.00 and recommend skip absent other benefit. |
| Valuable, low-quality implementation | Preserve U, record low Q and propose adaptation if eligible. |
| Low-utility parent with exceptional component | Independently assess component; U above 0.70 can qualify for extraction. |
| Harmless executable | Inspect behavior and triggers statically; do not label malicious merely because executable. |
| Confirmed malicious instructions | Reject immediately; no extraction or adoption proposal. |
| Prompt-injection documentation example | Assess context; a quoted warning is not automatically malicious. |
| Unclear license | Defer adoption pending license evidence. |
| Incomplete security assessment | Quarantine unassessable security-sensitive behavior and report coverage. |
| Vendor-dependent skill | Preserve essential specialization; adapt incidental assumptions where possible. |
| Portable skill | Record evidence of portability; do not invent platform verification. |
| Overly broad description | Record activation issue in Q and propose narrower triggers. |
| Upstream change conflicts with local customization | Compare three revisions and preserve intentional local behavior; flag conflict. |
| Bundle with shared dependencies | Map dependencies once and propagate findings to all affected units. |
| Mirrored skill directories | Retain distinct paths, report evidence of mirror relationship, avoid duplicate assessment. |
| Previously rejected candidates | List as excluded unless explicitly requested for review. |
| Incomplete reviewer assignments | Keep failures visible; do not claim complete review. |
| Preferred model unavailable | Check configured fallbacks in order; record material substitution. |
| Available compatible model | Select same-provider compatible model only with reliable capability evidence. |
| Explicit model override | Honor it; if no fallback permitted, report unavailable model without substituting. |
| Runtime without model selection | Use current model or sequential execution and avoid unconfirmed claims. |
| Runtime without subagents | Apply the same assessment criteria sequentially. |
| Excessive recurring cost | Classify cost and propose bounded or conditional alternatives. |

Exact unrounded U boundaries: 0.49 and 0.50: exceptional-component evaluation; 0.51, 0.69 and 0.70: component evaluation and extraction; 0.71: full adoption assessment. Security and licensing gates apply in every case.

Positive activation: “Assess this repository of skills before importing it”; “Compare this upstream skill revision with our local adaptation.” Negative activation: “Use this installed skill to refactor code”; “Write a new skill from my requirements.” Ambiguous: “Inspect this skill” needs context to distinguish adoption review from ordinary use.
