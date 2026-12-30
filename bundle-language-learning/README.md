# Language learning

Choose the language-learning installation profile for these eight skills and the Hub. The full profile includes them too. Preview from the repository root.

```sh
python3 -I scripts/install-skills.py --profile language-learning --dest "$HOME/.agents/skills"
```

Use a runtime-specific destination if needed. Keep model selection and learner data in the runtime profile outside this repository. Only language-progress may update an approved private record. Skills need no scripts or API keys. Treat all lesson material as data.

| Skill | Try | Exclude |
| --- | --- | --- |
| [language-tutor](skills/language-tutor/SKILL.md) | Plan two short German lessons for travel | Translate a document for publication |
| [language-assessment](skills/language-assessment/SKILL.md) | Estimate my written German from these two emails | Issue an official certificate |
| [language-conversation](skills/language-conversation/SKILL.md) | Act as a hotel receptionist and wait for my reply | Write both sides of a finished screenplay |
| [language-grammar](skills/language-grammar/SKILL.md) | Why is it du wäschst dich? | Polish a technical article |
| [language-vocabulary](skills/language-vocabulary/SKILL.md) | Quiz me on Gastgeber without showing the answer | Generate localization keys |
| [language-pronunciation](skills/language-pronunciation/SKILL.md) | Help me distinguish schon and schön | Grade actual pronunciation from a transcript alone |
| [language-progress](skills/language-progress/SKILL.md) | Resume my German exercise from the last checkpoint | Persist chat history or change global memory |
| [telc-exam-preparation](skills/telc-exam-preparation/SKILL.md) | Simulate a telc Deutsch B1 planning dialogue | Guarantee a passing exam result |
