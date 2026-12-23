# Scoring and eligibility

Score each criterion from 0.00 to 1.00 using evidence, confidence (High, Medium, Low), and a specific rationale. Anchors: 0.00 means evidence shows no value or complete failure for the criterion; 0.25 means substantial gaps and little demonstrated benefit; 0.50 means mixed evidence and partial effectiveness; 0.75 means strong evidence with limited gaps; 1.00 means complete, compelling evidence for the intended use. Intermediate values require justification. Unknown means insufficient evidence, not zero. If any required criterion is unknown, the dimension is unknown; do not compute a partial weighted score as a complete result.

| Intrinsic utility U | Weight |
| --- | ---: |
| Practical value | 0.30 |
| Impact on task outcomes | 0.25 |
| Specialized knowledge | 0.20 |
| Repeatability | 0.15 |
| Applicability within intended domain | 0.10 |

U measures capability independently of implementation quality and target coverage. Redundancy never reduces U. Do not penalize legitimate specialization solely because its domain is narrow.

| Implementation quality Q | Weight |
| --- | ---: |
| Technical correctness | 0.30 |
| Actionability | 0.20 |
| Verification and failure handling | 0.15 |
| Activation clarity | 0.10 |
| Structure and maintainability | 0.10 |
| Dependency management | 0.10 |
| Context efficiency | 0.05 |

| Adoption value A | Weight |
| --- | ---: |
| Capability gain | 0.35 |
| Improvement over existing behavior | 0.25 |
| Alignment with target workflows | 0.20 |
| Integration feasibility | 0.10 |
| Maintenance efficiency | 0.10 |

Compute A only when a target collection is available. An exact duplicate with no additional benefit has A = 0.00 regardless of its U. Calculate each dimension as the sum of criterion score times weight, without intermediate rounding. Do not combine dimensions into an overall score. Display two decimals, but apply thresholds to the unrounded U and disclose unrounded values near a boundary.

Security and licensing restrictions take precedence. Confirmed malicious content is rejected without extraction. Quarantine unassessable security-sensitive behavior; remediate and reassess findings before adoption readiness. Defer when material evidence, including license permission, is missing. For U > 0.70 assess full adoption; for 0.50 < U <= 0.70 evaluate useful components for extraction; for U <= 0.50 report findings and assess exceptional components independently. A component with independently assessed U > 0.70 may qualify for extraction regardless of parent U, subject to security and license gates. Use Q to plan implementation improvements and A to estimate target benefit. Recommend import, adapt, merge, extract, skip, quarantine or reject, or defer a decision for missing evidence.

Example: U criteria 0.80, 0.70, 0.90, 0.60, 0.80 yield 0.30×0.80 + 0.25×0.70 + 0.20×0.90 + 0.15×0.60 + 0.10×0.80 = 0.765, displayed 0.77; full adoption assessment is eligible if gates permit. If any input is unknown, U is unknown. Exact boundary examples: 0.49 and 0.50 get exceptional-component evaluation; 0.51, 0.69 and 0.70 get component evaluation and extraction; 0.71 gets full adoption assessment. For example, 0.704 displays 0.70 but remains above the threshold.

Preserve original scores and evidence. Independently evaluate proposed content using the same rubric and compare U, Q, A, context, dependencies and recurring execution costs. Label proposed scores estimates until relevant behavior is verified. Projected improvements cannot bypass original eligibility.
