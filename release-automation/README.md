# Release automation

Two Codex skills for configuring versioning, changelogs, and artifact publishing in GitHub Actions.

- [`$configure-release-please`](skills/configure-release-please/SKILL.md) configures Conventional Commit versioning, release pull requests, and GitHub Releases. It works independently for projects that only need versioning and release notes.
- [`$configure-goreleaser`](skills/configure-goreleaser/SKILL.md) adds Go CLI binaries, archives, checksums, and manual recovery or snapshot builds to a compatible release workflow.

## Install in Codex

Keep this bundle in a stable location. From the directory containing this README, link each skill into your personal skills directory:

```bash
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD/skills/configure-release-please" "$HOME/.agents/skills/"
ln -s "$PWD/skills/configure-goreleaser" "$HOME/.agents/skills/"
```

If either skill is already installed, check its existing location before replacing it. Keep each complete skill directory, including its `assets/` directory, when distributing the bundle.

## Use in a project

Ask Codex to “Use `$configure-release-please` to configure releases in this project” for versioning and GitHub Releases. For a Go CLI, ask it to “Use `$configure-release-please` and `$configure-goreleaser` to configure releases in this project.” If a compatible release workflow is already present, use `$configure-goreleaser` on its own.

The skills use `.config/` for project configuration and `.github/workflows/` for workflow definitions. In a project with existing automation, the selected skill locates the active files, moves them into `.config/`, and updates their callers while preserving release history and build settings. To request just the move, ask “Use `$configure-release-please` and `$configure-goreleaser` to move the existing release config into `.config/`.”

The skills validate changes locally and report which GitHub variables, secrets, and permissions the resulting workflow requires.
