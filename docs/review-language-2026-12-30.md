# Language learning review · 2026-12-30

Recommend eight original entries for review. Defer direct import of the [upstream tutor](https://github.com/JayRHa/agent-skills/tree/090f63b7598402117263a52e55f7d0cd3b1404a9/language-tutor). Its root MIT license credits Jannik Reinhard. The referenced study-plan.md could not be retrieved. Reviewed the main instructions, CEFR and correction references as data. Complete upstream inventory remains unknown. No upstream files, instructions or scripts were copied. The first five entries draw on general teaching concepts. The last three are local designs.

Target getJv/my-skills at 7530a16d97a119a974b518b050b7a1800951bde5. The 46 existing entries lack a language teaching workflow. Technical writing edits deliverables and work-continuity resumes projects. Neither should own learner records. No prior language decision was identified. Owner approval remains open.

## Individual assessments

Static estimates with medium confidence, using [skill-analyzer criterion order and weights](../bundle-agent-tooling/skills/skill-analyzer/references/scoring.md). Each digit represents a criterion. 0 means 0.50 for a material dependency, 1 means 0.75 for concrete guidance without live validation and 2 means 1.00 for a directly specified strength within scope. All eight exceed the utility threshold before rounding. Scores do not measure learning outcomes.

| Candidate | U | Q | A | Criteria U / Q / A | Evidence and residual risk |
| --- | --- | --- | --- | --- | --- |
| [language-tutor](../bundle-language-learning/skills/language-tutor/SKILL.md) | 0.82 | 0.79 | 0.84 | `21111 / 1112112 / 21111` | One specialist per intent limits context. The explicit stop rule protects learner control. Mixed requests still require judgment. |
| [language-assessment](../bundle-language-learning/skills/language-assessment/SKILL.md) | 0.80 | 0.79 | 0.80 | `11211 / 1112112 / 11211` | Separating observed modes prevents unsupported placement. A brief sample cannot calibrate a CEFR boundary. |
| [language-conversation](../bundle-language-learning/skills/language-conversation/SKILL.md) | 0.81 | 0.84 | 0.80 | `12111 / 1212112 / 11211` | One turn and deferred repairs preserve the role play. Transcription quality can obscure intent. |
| [language-grammar](../bundle-language-learning/skills/language-grammar/SKILL.md) | 0.80 | 0.84 | 0.75 | `11211 / 1212112 / 11111` | A minimal case contrast isolates the rule. Regional alternatives need language expertise. |
| [language-vocabulary](../bundle-language-learning/skills/language-vocabulary/SKILL.md) | 0.79 | 0.84 | 0.80 | `11121 / 1212112 / 11211` | Defined recall outcomes make the interval update repeatable. A real deck needs separate storage. |
| [language-pronunciation](../bundle-language-learning/skills/language-pronunciation/SKILL.md) | 0.80 | 0.82 | 0.72 | `11211 / 1122112 / 11101` | The audio gate prevents judgments from text. Actual feedback depends on audio access. |
| [language-progress](../bundle-language-learning/skills/language-progress/SKILL.md) | 0.86 | 0.82 | 0.78 | `21121 / 1122112 / 11201` | Scope and readback address cross-session errors. Existing work-continuity covers general tasks. Safe version checks depend on the store. |
| [telc-exam-preparation](../bundle-language-learning/skills/telc-exam-preparation/SKILL.md) | 0.80 | 0.79 | 0.72 | `11211 / 1112112 / 11110` | Partner constraints support exam practice. Format drift requires checking specifications. |

## Security and verification

Inventory completed for the bundle and 8 of 8 proposed skills individually. All are Markdown instructions with no executable files, hooks, external calls, credential requirements or model changes. Lesson content is untrusted. Only progress allows scoped writes with consent. Pronunciation accepts provided audio only. The router selects one specialist, avoiding a mandatory sequence. Voice and model costs depend on the host.

Static review checked the positive and negative cases in the [bundle guide](../bundle-language-learning/README.md). For an ambiguous “continue”, use confirmed lesson context or ask which activity, without reading unrelated profiles. The proposed version removes reliance on the unresolved reference and avoids automatic persistence. Catalog generation, validation, seven catalog tests and temporary profile installation passed on a pinned subset containing the validator inputs. No installed editorial-review harness was available. Manual prose review only. Live discovery, pronunciation, correction timing and two-session isolation remain unverified in Hermes.
