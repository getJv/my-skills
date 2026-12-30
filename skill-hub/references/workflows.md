# Routing examples

Use these as selection guidance, not as mandatory pipelines.

| Intent | Primary | Conditional complements | Avoid |
| --- | --- | --- | --- |
| Coordinate language study | language-tutor | one requested specialist, language-progress for scoped resume or authorized save | automatic recording or persistence |
| Refine a prompt | sharpen | implementation-handoff for agreed complex plan | implementing |
| Investigate a Phaser memory leak | phaser-development | dependency-inspection, benchmark-checklist, verification-planning | whole-repo codemap without request |
| Plan tests for a multiplayer lobby | e2e-tests | playwright-best-practices, property-based-testing for state invariants | browser launch for planning only |
| Review TypeScript throughput | engineering-review | benchmark-checklist, typescript-best-practices | unrelated refactor |
| Review GitHub issue and merged PR | github-review | iss-audit, pr-post-audit | merge or close without authorization |
| Configure Go release automation | release-automation | configure-release-please, configure-goreleaser | publishing or unrelated pnpm setup |
| Check release candidate | release-readiness | pr-post-audit for uncovered changes | tags or publish |
| Update public product guide | reflect-public-docs | technical-writing, fact-check as warranted, editorial-review once | internal-only reflection unless requested |
| Make sprites | sprite-production | fal-visual-media only by explicit provider choice | implicit paid generation |
| Verify article claims | fact-check | editorial-review if editing requested | external agent dispatch |
| Assess external skills | skill-analyzer | editorial-review if needed | running candidates |
| Maintain catalog | skill-maintainer | agent-instructions if requested | editing generated index manually |
| Discover skills only | skill-hub | none | executing recommended actions |

If the user asks to do several distinct tasks, select one primary for each
task. A router must not invoke its caller or auto-install a missing specialist.
