# GitHub Actions trust-boundary review

Apply when GitHub workflows or local actions exist. Read definitions and referenced scripts statically before executing project code. Pin the reviewed revision and scope; do not assume every actor is anonymous, or that first-party tags, action inputs or authenticated users are inherently trusted.

For each relevant event and job, trace:

1. Trigger and actor; forks, comments, dispatch inputs, tags, reusable-workflow callers and changed files where applicable. Record who controls each value and which checks actually authorize it.
2. Event data into expressions, environment, arguments, action inputs and shell evaluation; then the checked-out revision and code executed. Escaping and validation depend on the receiving context.
3. Job and workflow token permissions, secrets, OIDC, environment approval, runner isolation and inherited capabilities. Check effective settings, not just repository defaults.
4. Artifacts, caches and outputs across jobs, workflows and privilege boundaries. Identify producer, consumer, integrity controls and whether untrusted code can affect a privileged step.
5. Report a finding only with an evidenced path, required actor/control, reachable sensitive operation and impact; classify missing configuration as uncertain. Prefer safe static evidence and synthetic fixtures. Do not trigger production workflows or expose credentials during review.

Inspired by [Sentry GHA review](https://github.com/getsentry/skills/blob/6bc9c0e69772c3511c424a063e78f396566927dd/skills/gha-security-review/SKILL.md); independently written, no upstream scripts copied.

## AI agents in CI

If a job invokes an agent, trace user-controlled issue/PR text, logs, artifacts,
repository files and indirect environment values into its prompt or tools.
Inspect referenced local actions and reusable workflows, tool permissions,
credential exposure, sandbox and output handling. An allowlist alone does not
prove containment. Assess actual settings, actor authority and reachable effects;
report unresolved paths as unknown. Do not run external workflows or submit
synthetic prompts to production. Concept: [Trail of Bits agentic-actions-auditor](https://github.com/trailofbits/skills/tree/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/agentic-actions-auditor).
