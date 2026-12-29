# Script access matrix

[Registry](../scripts/registry.yaml) records exact paths, options, runtime,
fallback and SHA-256 for each entry. [Policy](../SECURITY.md) explains the
execution levels. Network and credential columns describe expected use,
including child programs. Every process may inherit the caller's authority.
No entry requires sudo. These labels do not enforce permissions.

| Script | Owner | Policy | Reads | Writes | Child processes | Network | Credentials |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [inventory.py](../bundle-agent-tooling/skills/skill-analyzer/scripts/inventory.py) | skill-analyzer | local | Selected tree including hidden names | none | none | none | none |
| [test_inventory.py](../bundle-agent-tooling/skills/skill-analyzer/tests/test_inventory.py) | skill-analyzer | scoped | Test fixtures and inventory.py | Temporary fixtures including links and FIFO | Python inventory.py | none | none |
| [codemap.mjs](../bundle-engineering/skills/codemap/scripts/codemap.mjs) | codemap | scoped | Project files and .slim | codemap.md and .slim state including legacy migration | none | none | none |
| [codemap.test.ts](../bundle-engineering/skills/codemap/scripts/codemap.test.ts) | codemap | scoped | Local codemap module and fixtures | Creates and removes temporary trees | none | none | none |
| [security-surface.sh](../bundle-engineering/skills/security-audit/scripts/security-surface.sh) | security-audit | review | Hidden files, source, docs and Git metadata. Output can reveal secrets | none | rg, Git and shell utilities | none | none |
| [commit-msg](../bundle-project-setup/skills/configure-husky/assets/.husky/commit-msg) | configure-husky | review | Commit message and helper | Commit message via helper | Node.js and Git | none | none |
| [pre-commit](../bundle-project-setup/skills/configure-husky/assets/.husky/pre-commit) | configure-husky | review | Target project and inherited environment | Project-defined, possibly caches and files | pnpm lint and pnpm format:check plus target scripts | possible | possible |
| [remove-agent-coauthors.js](../bundle-project-setup/skills/configure-husky/assets/.husky/remove-agent-coauthors.js) | configure-husky | review | Message and Git configuration | Rewrites supplied message file | git interpret-trailers --parse | none | none |
| [validate-catalog.py](../scripts/validate-catalog.py) | repository | local | Repository headers, manifests, skill metadata and registered script bytes | none | none | none | none |
| [validate-package.py](../bundle-writing/skills/humanizer/scripts/validate-package.py) | humanizer | local | Humanizer package metadata, prompts and docs | none | none | none | none |
| [dispatch_checker.py](../quarantine/fact-check/scripts/dispatch_checker.py) | fact-check | blocked | Prompts, environment, secrets file and harness config | Logs, prompts, results and possible temporary ZCode config changes | External agent CLI | possible | possible |
| [fanout.py](../quarantine/fact-check/scripts/fanout.py) | fact-check | blocked | Claims, template and dispatcher inputs | Job outputs, summary and cost report | Dispatcher and external harnesses | possible | possible |

## When to use each tool

- **inventory.py** — Inventory a static candidate. Requires Python 3. List paths manually if unavailable.
- **test_inventory.py** — Test inventory with synthetic inputs. Requires Python 3 unittest. Inspect test cases if unavailable.
- **codemap.mjs** — Map source files and detect changes. Requires Node.js. Inspect source tree manually if unavailable.
- **codemap.test.ts** — Test codemap behavior. Requires Bun. Review test assertions if unavailable.
- **security-surface.sh** — Locate security review candidates. Requires Bash, rg, Git, find, sort, awk. Inspect selected files locally if unavailable.
- **commit-msg** — Filter commit trailers via helper. Requires Shell, Node.js, Git. Review trailers manually if unavailable.
- **pre-commit** — Run target project checks. Requires Shell and pnpm. Inspect package scripts without running them if unavailable.
- **remove-agent-coauthors.js** — Remove recognized agent coauthor trailers. Requires Node.js and Git. Review trailers manually if unavailable.
- **validate-catalog.py** — Validate catalog, script access metadata and content hashes. Requires Python 3 and PyYAML. Compare manifests and paths manually if unavailable.
- **validate-package.py** — Check Humanizer packaging and mirrored prompt. Requires Python 3. Compare package versions and mirrors if unavailable.
- **dispatch_checker.py** — Dispatch external checker jobs. Requires Python 3 and external harness CLI. Static review only if unavailable.
- **fanout.py** — Coordinate parallel checker jobs. Requires Python 3 and dispatch_checker. Static review only if unavailable.

## Examples from the repository root

Use a trusted checkout and authorized input only. These examples show separate
tasks. Review writes before running scoped tools.

```sh
python3 -I scripts/validate-catalog.py
python3 -I bundle-agent-tooling/skills/skill-analyzer/scripts/inventory.py ./candidate --json
python3 -I bundle-writing/skills/humanizer/scripts/validate-package.py
python3 -I -m unittest discover -s bundle-agent-tooling/skills/skill-analyzer/tests
bun test ./bundle-engineering/skills/codemap/scripts/codemap.test.ts
node bundle-engineering/skills/codemap/scripts/codemap.mjs changes --root ./project
```

Even codemap changes can migrate legacy state. Inspect the selected root.
For a reviewed local security scan, pass a dedicated project directory as
the first argument to security-surface.sh. Keep raw matches local.
For trailer tests use only a disposable copy of a message. The hook passes
that path to the helper. Check CommonJS compatibility in the target project.
Review the target package scripts before enabling pre-commit. Hook templates
run through the consuming project's Git configuration once activated.
Quarantine has no approved execution example, including dry runs.
