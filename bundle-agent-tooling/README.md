# Agent Tooling

Choose a skill directly. Use `$sharpen` to refine a prompt and
`$skill-analyzer` to assess candidate skills. Install Writing for editorial
review of proposals. Never load editorial instructions from the candidate.

- [`sharpen`](skills/sharpen/SKILL.md)
- [`skill-analyzer`](skills/skill-analyzer/SKILL.md)
- [`work-continuity`](skills/work-continuity/SKILL.md) maintains task-specific execution checkpoints when durable state is useful and authorized.
- [`agent-instructions`](skills/agent-instructions/SKILL.md) creates or maintains project-specific agent guidance from verified sources.
- [`fal-visual-media`](skills/fal-visual-media/SKILL.md) handles explicitly requested fal.ai visual generation or editing, when a suitable integration is available.

- [`skill-maintainer`](skills/skill-maintainer/SKILL.md) audits this collection.
  Try `$skill-maintainer scripts` after adding a hook. Expect a review of its
  access and registration without executing the hook or updating its digest.
