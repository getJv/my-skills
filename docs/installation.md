# Install skills into your agents

Use one trusted, stable checkout of this repository on each machine where
agents run. After reviewing and merging updates, pull them into that checkout.
The installer uses only Python 3 standard library and the checked-in generated
index. Maintenance and CI use PyYAML separately.

From the checkout root, preview first:

```sh
python3 -I scripts/install-skills.py --profile full --dest "$HOME/.agents/skills"
```

Apply after reviewing the plan:

```sh
python3 -I scripts/install-skills.py --profile full --dest "$HOME/.agents/skills" --apply
```

Add `--prune` to both commands to include retired and out-of-profile links
recognized as belonging to **this checkout**. No actual directory, local copy,
customization, unrelated link or link pointing to another checkout is removed.
A collision prevents all planned writes for that destination until resolved manually. Separate installer calls are not a single transaction. The installer
is intended for an exclusive maintenance session; do not run competing installers
or move the source checkout while applying. Keep the destination outside this repo.

## Choose a profile

See [the handbook](skills-handbook.md) for profile counts and skill purposes.
Full includes every active skill. Minimal includes Core plus the Hub. Backend,
game-dev, devops, github-review, skill-curator and writing select their relevant
domains. Game-dev excludes the paid fal.ai provider skill by default.
Hub-only installs only skill-hub; selected specialist instructions need a
trusted accessible checkout and a runtime that permits reading them. Do not
expect a copied Hub or remote-only agent to discover those instructions
automatically. Use a native profile when portability matters.

## Runtime directories

Choose the actual discovery directory of each installed CLI. The examples are
documented defaults; versions, environment variables and profile settings can
change behavior. Avoid installing duplicate copies of the same names into
multiple directories a single CLI scans.

| Runtime | Typical user directory | Workspace or note |
| --- | --- | --- |
| Codex | `~/.agents/skills` | `.agents/skills` in the consuming project |
| Gemini CLI | `~/.gemini/skills` or `~/.agents/skills` | `.gemini/skills` or `.agents/skills` |
| OpenCode | `~/.config/opencode/skills` or `~/.agents/skills` | `.opencode/skills` or `.agents/skills` |
| Claude Code | `~/.claude/skills` | `.claude/skills` |
| Antigravity | `~/.gemini/config/skills` | `.agents/skills` |
| Hermes | `~/.hermes/skills` | Configurable external skill directories; use a separate profile directory if desired |

For example, select a backend profile on Hermes and game development for
a consuming workspace:

```sh
python3 -I scripts/install-skills.py --profile backend --dest "$HOME/.hermes/skills"
python3 -I scripts/install-skills.py --profile game-dev --dest /path/to/game/.agents/skills
```

Repeat with `--apply` after inspection. On a remote VPS maintain its own trusted
checkout; links to your laptop do not work there. If a CLI cannot follow links,
use its supported link/install mechanism or copy complete selected directories
and remember to refresh copies manually. Keep reference files and assets.

After applying the links, follow the [verification steps](#verify-installation).

Sources: [Codex](https://developers.openai.com/codex/skills/),
[Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/),
[OpenCode](https://opencode.ai/docs/skills/),
[Claude Code](https://code.claude.com/docs/en/skills),
[Antigravity](https://antigravity.google/docs/skills/),
[Hermes](https://hermesagent.com/docs/user-guide/features/skills).

## Migrate an existing load skill script

Replace recursive directory scanning with the catalog-selected directories.
For scripts that already know their own destinations, obtain an absolute
newline-delimited list from the installer:

```sh
python3 -I scripts/install-skills.py --profile full --list
```

Prefer calling the installer once per destination if the existing script
manages symbolic links. It recognizes the former bundle paths and historical
top-level skill links. Use `--prune` only to remove known collection links
you no longer want. Inspect any unfamiliar or copied files first. In a shell
wrapper use quoted arguments; do not use recursive `find -name SKILL.md`, which
can install nested vendored packages or non-catalog material.

Saved prompts referring to `clonedeps` should use `dependency-inspection`.
Replace `release` with `release-readiness` for readiness checks and follow
the consuming project's authorized publication procedure for actual releases.
`fact-check` and `verification-planning` retain their names. The former
bundle-e2e-tests, bundle-github-review and bundle-release-automation paths
have moved. Most other skill names are unchanged.


### Fish loader example

Save this function in `~/.config/fish/functions/loadskills.fish`. Adjust
`source_dir` to your checkout and keep only destinations your installed agents
actually use. This example preserves the six directories from an older
multi-agent loader; they are not required defaults for every CLI. In particular,
avoid duplicate discovery through legacy Codex and OpenCode directories if the
runtime already reads the shared directory.

```fish
function loadskills --description 'Install My Skills profiles into agent directories'
    argparse 'a/apply' 'p/profile=' -- $argv
    or return 2

    if test (count $argv) -ne 0
        echo "Usage: loadskills [--profile NAME] [--apply]" >&2
        return 2
    end

    set -l source_dir "$HOME/projects/my-skills"
    set -l installer "$source_dir/scripts/install-skills.py"
    set -l profile full

    if set -q _flag_profile
        set profile "$_flag_profile"
    end

    if not test -f "$installer"
        echo "loadskills: installer not found: $installer" >&2
        return 1
    end

    set -l targets \
        "$HOME/.claude/skills" \
        "$HOME/.agents/skills" \
        "$HOME/.codex/skills" \
        "$HOME/.config/opencode/skills" \
        "$HOME/opencode/.opencode/skills" \
        "$HOME/.gemini/config/skills"

    for target in $targets
        printf '\nChecking: %s\n' "$target"
        python3 -I "$installer" --profile "$profile" --dest "$target" --prune
        or return 1
    end

    if not set -q _flag_apply
        echo "Preview complete. Use --apply to install."
        return 0
    end

    for target in $targets
        printf '\nInstalling: %s\n' "$target"
        python3 -I "$installer" --profile "$profile" --dest "$target" --prune --apply
        or return 1
    end

    echo "My Skills installation complete."
end
```

Add `$HOME/.hermes/skills` or `$HOME/.gemini/skills` if those are discovery
directories for your Hermes or Gemini CLI installation.

Preview all configured destinations, then apply:

```fish
loadskills
loadskills --apply
```

For a narrower selection, use `loadskills --profile backend`, followed by
`loadskills --profile backend --apply` after reviewing the plan. Because the
wrapper uses `--prune`, changing profiles removes recognized, out-of-profile
collection links at every configured destination.

For future updates:

```fish
git -C ~/projects/my-skills pull --ff-only
loadskills
loadskills --apply
```

Use the same profile when previewing and applying. The wrapper checks every
destination before starting writes; an error stops the loop. It is not a
transaction across directories: a failure during apply can leave earlier
destinations updated. Stop other installers and agent maintenance tasks before
applying. Re-run the preview after correcting any error.

## Resolve installation conflicts

A preview or apply can report:

```text
conflict (preserved): /home/example/.agents/skills/reflect
Installation error: Resolve conflicts manually; no changes applied
```

This means the destination name already exists but the installer cannot
identify it as a link it manages. For example, an earlier installation may
have copied the complete `reflect` or `humanizer` directory rather than
linking it to the checkout. The installer cannot know whether that copy
contains personal edits. It also protects regular files, links to another
checkout and unrecognized or dangling links.

| Action | Meaning |
| --- | --- |
| `keep` | Already points to the correct skill directory. |
| `create` | Create a missing symbolic link. |
| `update` | Repoint a recognized old collection link to the current path. |
| `remove` | With `--prune`, remove a recognized retired or out-of-profile link. |
| `conflict (preserved)` | Leave the existing entry untouched and stop before applying changes to that destination. |

1. Inspect the exact path reported by the installer. For example:

   ```sh
   ls -ld -- "$HOME/.agents/skills/reflect"
   ```

   On Linux, a leading `d` indicates a real directory and a leading `l`
   indicates a symbolic link. A link can still be stale; inspect its target
   using `readlink -- "$HOME/.agents/skills/reflect"`.

2. Decide whether the entry is disposable or contains material you need.
   If you need it, move it outside all agent discovery directories first.
   Do not delete third-party skills or unrelated links merely to make the
   installer pass. If your trusted checkout is the source of truth and you
   have confirmed the reported entry is an obsolete copy, remove only that
   specific entry. Do not remove the whole skills directory. A symbolic
   link should be removed with `rm -- PATH` without a trailing slash; for
   a confirmed disposable real directory, use `rm -ri -- PATH` and review
   the prompts. Replace PATH with the exact reported path.
3. Preview again. Repeat inspection for any remaining conflicts. With a
   multi-destination wrapper, a conflict in one directory can hide conflicts
   in later directories until you resolve the first one.
4. Apply only after the preview succeeds. Re-run it afterward: existing
   correct links should report `keep`.

In a normal update, recognized links are updated automatically. This manual
cleanup is only needed when the destination contains a conflicting entry.
The installer does not delete unrecognized, out-of-profile copies; review
legacy installations separately.

## Verify installation

First, check that every selected directory is accessible through its installed
symbolic link. Run this read-only Fish example on Linux from the checkout root,
adjusting the profile and destination to match the installation:

```fish
set -l dest "$HOME/.gemini/config/skills"
if set -l sources (python3 -I scripts/install-skills.py --profile full --list)
    for source in $sources
        set -l name (basename "$source")
        if not test -L "$dest/$name"; or not test -f "$dest/$name/SKILL.md"
            echo "Missing or invalid link: $name"
        else
            set -l actual (realpath -- "$dest/$name")
            if test "$actual" != "$source"
                echo "Unexpected link target: $name"
            end
        end
    end
else
    echo "Could not read the installation index" >&2
end
```

No missing or unexpected links means the selected directories are present at
that destination. It does not prove that the agent has loaded them.

Next, start a fresh agent session or use the runtime's reload command when
available. Inspect the native inventory (for example, Gemini CLI supports
`/skills list` and `/skills reload`). Compare the complete inventory with
the selected profile using `python3 -I scripts/install-skills.py --profile full --list`
or the [handbook](skills-handbook.md).

A reload summary such as `21 added, 10 updated, 0 removed` lists changes
relative to the previous inventory. Unchanged skills are not necessarily
listed. The total may include built-in, workspace or separately installed
skills. Neither a larger total than the profile nor an omitted name in the
change summary proves that all selected skills were discovered.

Check that `skill-hub` is available, then ask for a recommendation without
execution. If a specialist is missing from native discovery despite a valid
link, inspect the agent's actual configured skill directory, duplicate names
and support for symbolic links. The repository validator does not test every
runtime's discovery behavior.
