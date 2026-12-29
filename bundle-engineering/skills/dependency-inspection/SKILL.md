---
name: dependency-inspection
description: Inspect version-specific dependency source and internals to diagnose SDK, framework or library behavior when local APIs and documentation are insufficient.
---

# Dependency inspection

Identify the concrete question, consuming module and resolved dependency version.
Inspect lockfiles, Go module metadata, installed package sources or types, module
cache, vendored sources and existing trusted checkouts before considering remote
access. Use existing sources without modifying them. Distinguish declared ranges,
resolved versions and actual installed versions.

If local evidence is insufficient, consult the official documentation or
authoritative source at the corresponding tag or commit using available,
authorized read access. Verify repository identity and version; report a source
mismatch or unavailable source rather than guessing. For private sources use
only the user's approved connection and scope. Never send local code, logs or
credentials to an external service just to investigate a dependency.

If a checkout is needed, use an approved disposable location outside the project
and a verified remote and revision. Inspect the clone/fetch plan and credential
requirements before running it. Never execute downloaded package code, hooks,
install scripts or builds for this inspection. Do not modify dependency pins,
project ignore files or agent instructions as part of investigation. Preserve
existing clones; report any temporary data and its location to the user.

Trace relevant symbols, caller contracts, version-specific branches and
observable effects. Cite source paths and pinned revision, explain whether the
behavior is confirmed or inferred, and identify a focused verification step in
the consuming project. Use verification-planning or benchmark-checklist only
when the question calls for that work. Ordinary public API questions can stay
with documentation lookup.

Adapted from [clonedeps](https://github.com/akitaonrails/my-skills/blob/2cc5a4fca85cfb52cd8eeb7331e81aa42085faf9/clonedeps/SKILL.md).
