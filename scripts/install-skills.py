"""Preview or install a catalog profile as links from a trusted local checkout."""
import argparse
import json
import os
from pathlib import Path
import re
import tempfile

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "skill-hub/references/install-index.json"
# Old catalog names and their exact paths, for migration only.
RETIRED = {
    "clonedeps": ("quarantine/clonedeps", "clonedeps"),
    "release": ("quarantine/release", "release"),
}
MOVED = {
    "sharpen": "bundle-agent-tooling", "work-continuity": "bundle-agent-tooling",
    "implementation-handoff": "bundle-engineering", "phaser-development": "bundle-engineering",
    "sprite-production": "bundle-engineering", "fal-visual-media": "bundle-agent-tooling",
    "property-based-testing": "bundle-engineering",
    "e2e-tests": "bundle-e2e-tests", "agent-browser": "bundle-e2e-tests",
    "playwright-best-practices": "bundle-e2e-tests",
    "github-review": "bundle-github-review", "iss-audit": "bundle-github-review",
    "pr-audit": "bundle-github-review", "pr-post-audit": "bundle-github-review",
    "github-resolution": "bundle-github-review",
    "release-automation": "bundle-release-automation",
    "configure-release-please": "bundle-release-automation",
    "configure-goreleaser": "bundle-release-automation",
}


def load_index():
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    if index["version"] != 2:
        raise ValueError("Unsupported index version")
    skills = {}
    for name, relative in index["skills"].items():
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            raise ValueError(f"Invalid skill name: {name}")
        path = Path(relative)
        if not (path.parts == (name,) or
                len(path.parts) == 3 and re.fullmatch(r"bundle-[a-z0-9-]+", path.parts[0])
                and path.parts[1:] == ("skills", name)):
            raise ValueError(f"Invalid skill path: {relative}")
        source = ROOT / path
        if source.resolve() != source or not (source / "SKILL.md").is_file():
            raise ValueError(f"Missing or noncanonical skill: {relative}")
        skills[name] = source
    profiles = index["profiles"]
    if set(profiles["full"]) != set(skills) or profiles["hub-only"] != ["skill-hub"]:
        raise ValueError("Invalid full or hub-only profile")
    for name, selection in profiles.items():
        if len(selection) != len(set(selection)) or not set(selection) <= skills.keys() or "skill-hub" not in selection:
            raise ValueError(f"Invalid profile: {name}")
    return skills, profiles


def known_targets(name, skills):
    if name in RETIRED:
        return {ROOT / p for p in RETIRED[name]}
    if name not in skills:
        return set()
    paths = {skills[name], ROOT / name}
    if name in MOVED:
        paths.add(ROOT / MOVED[name] / "skills" / name)
    if name in ("release-automation", "configure-release-please", "configure-goreleaser"):
        paths.add(ROOT / "release-automation/skills" / name)
    if name in ("fact-check", "verification-planning"):
        paths.add(ROOT / "quarantine" / name)
    return paths


def link_target(path):
    if path.is_symlink():
        # Normalize relative link and .. components without following an
        # arbitrary final target or crossing into another checkout.
        return Path(os.path.abspath(path.parent / os.readlink(path)))
    return None


def plan(dest, skills, selected, prune):
    actions, conflicts = [], []
    for name in selected:
        target, source = dest / name, skills[name]
        link = link_target(target)
        if link == source:
            actions.append(("keep", target, source))
        elif link in known_targets(name, skills):
            actions.append(("update", target, source))
        elif target.exists() or target.is_symlink():
            conflicts.append(target)
        else:
            actions.append(("create", target, source))
    if prune and dest.is_dir():
        for target in sorted(dest.iterdir()):
            if target.name not in selected and link_target(target) in known_targets(target.name, skills):
                actions.append(("remove", target, None))
    return actions, conflicts


def apply(actions, dest, skills):
    dest.mkdir(parents=True, exist_ok=True)
    for action, path, source in actions:
        if action == "keep":
            continue
        if action == "create":
            path.symlink_to(source, target_is_directory=True)
        elif action == "remove":
            if link_target(path) not in known_targets(path.name, skills):
                raise ValueError(f"Link changed since preview: {path}")
            path.unlink()
        elif action == "update":
            if link_target(path) not in known_targets(path.name, skills):
                raise ValueError(f"Link changed since preview: {path}")
            with tempfile.TemporaryDirectory(prefix=".skill-link-", dir=dest) as temp:
                link = Path(temp) / "link"
                link.symlink_to(source, target_is_directory=True)
                os.replace(link, path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", default="full")
    parser.add_argument("--dest", type=Path, help="Explicit runtime skill directory")
    parser.add_argument("--list", action="store_true", help="Print selected absolute source directories, no writes")
    parser.add_argument("--apply", action="store_true", help="Apply link changes; default is preview")
    parser.add_argument("--prune", action="store_true", help="Include removal of recognized out-of-profile/retired links")
    args = parser.parse_args()
    try:
        skills, profiles = load_index()
        if args.profile not in profiles:
            raise ValueError(f"Unknown profile {args.profile}; choose {', '.join(profiles)}")
        selected = profiles[args.profile]
        if args.list:
            if args.apply or args.prune or args.dest:
                raise ValueError("--list cannot be combined with destination or changes")
            for name in selected:
                print(skills[name])
            return
        if args.dest is None:
            raise ValueError("--dest is required unless listing")
        dest = args.dest.expanduser().resolve()
        if dest == ROOT or ROOT in dest.parents:
            raise ValueError("Choose an installation directory outside the collection")
        if dest.exists() and not dest.is_dir():
            raise ValueError(f"Destination is not a directory: {dest}")
        actions, conflicts = plan(dest, skills, selected, args.prune)
        for action, target, source in actions:
            print(f"{action:6} {target}" + (f" -> {source}" if source else ""))
        if conflicts:
            for target in conflicts:
                print(f"conflict (preserved): {target}")
            raise ValueError("Resolve conflicts manually; no changes applied")
        if args.apply:
            apply(actions, dest, skills)
        else:
            print("Preview only. Add --apply to make the listed changes.")
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"Installation error: {exc}\n")


if __name__ == "__main__":
    main()
