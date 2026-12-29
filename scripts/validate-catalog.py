"""Validate direct skill discovery and bundle dependencies with PyYAML."""
import argparse
import json
import hashlib
import os
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path, version=2):
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    require(data["version"] == version, f"Unsupported version in {path}")
    return data


SCRIPT_TYPES = set(".py .pyw .sh .bash .zsh .fish .js .mjs .cjs .ts .tsx .jsx "
                   ".rb .pl .php .lua .ps1 .bat .cmd".split())


def discover_scripts():
    """Inspect file names, modes and shebangs without importing any script."""
    def fail(error):
        raise error

    for folder, dirs, files in os.walk(ROOT, onerror=fail):
        base = Path(folder)
        dirs[:] = sorted(set(dirs) - {".git", ".venv", "__pycache__", "node_modules"})
        for name in dirs + files:
            path = base / name
            require(not path.is_symlink(), f"Review symlink separately: {path}")
        for name in sorted(files):
            path = base / name
            require(path.is_file(), f"Unsupported file: {path}")
            with path.open("rb") as stream:
                header = stream.read(2)
            if (path.suffix.lower() in SCRIPT_TYPES or header == b"#!"
                    or path.stat().st_mode & 0o111 or ".husky" in path.parts):
                yield path.relative_to(ROOT).as_posix()


def validate_scripts(skills):
    entries = read(ROOT / "scripts/registry.yaml", version=1)["scripts"]
    registered = set()
    discovered = set(discover_scripts())
    for item in entries:
        name = item["path"]
        require(name not in registered, f"Duplicate script: {name}")
        registered.add(name)
        require(name in discovered, f"Stale script registration: {name}")
        parts = Path(name).parts
        blocked = parts[0] == "quarantine"
        owner = parts[1] if blocked else "repository"
        if parts[0].startswith("bundle-") and parts[1] == "skills":
            owner = parts[2]
            require(owner in skills, f"Unknown skill: {owner}")
        if parts[:2] == ("vendor", "humanizer"):
            owner = "humanizer"
            require(owner in skills, f"Unknown skill: {owner}")
        require(item["owner"] == owner, f"Wrong owner: {name}")
        require(item["policy"] in {"local", "scoped", "review", "blocked"}
                and blocked == (item["policy"] == "blocked"), f"Invalid policy: {name}")
        for key in ("purpose", "runtime", "arguments", "reads", "writes",
                    "processes", "fallback"):
            require(isinstance(item.get(key), str) and item[key].strip(),
                    f"Missing {key}: {name}")
        for key in ("network", "credentials"):
            require(item.get(key) in ("none", "possible", "required"),
                    f"Invalid {key}: {name}")
        digest = hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
        require(item["sha256"] == digest, f"Review changed script: {name}")
    require(registered == discovered,
            f"Unregistered scripts: {sorted(discovered - registered)}")
    return len(entries)


RELATIONS = ("required", "optional", "delegates", "related")


def unique(items, label):
    require(isinstance(items, list) and all(isinstance(x, str) for x in items)
            and len(items) == len(set(items)), f"Invalid or duplicate list: {label}")
    return set(items)


def acyclic(graph, label):
    done = set()

    def visit(name, stack):
        require(name not in stack, f"{label} cycle: " + " -> ".join(stack + [name]))
        if name not in done:
            for dep in graph[name]:
                visit(dep, stack + [name])
            done.add(name)

    for name in graph:
        visit(name, [])


def inventory():
    catalog = read(ROOT / "catalog.yaml")
    bundles = catalog["bundles"]
    standalone = catalog["standalone"]
    found = {p.name for p in ROOT.glob("bundle-*") if p.is_dir()}
    require(unique(bundles, "bundles") == found, "Catalog and bundle directories differ")
    root_skills = {p.name for p in ROOT.iterdir() if p.is_dir() and (p / "SKILL.md").is_file()}
    require(unique(standalone, "standalone") == root_skills, "Standalone inventory differs")
    require("skill-hub" in root_skills, "Missing skill-hub")
    graph, manifests, skills = {}, {}, {}

    def add(skill, folder, bundle):
        path = folder / "SKILL.md"
        require(skill not in skills and skill == folder.name, f"Duplicate or invalid skill {skill}")
        require(skill and all(c in "abcdefghijklmnopqrstuvwxyz0123456789-" for c in skill)
                and not skill.startswith("-") and not skill.endswith("-"), f"Invalid skill name: {skill}")
        lines = path.read_text(encoding="utf-8").splitlines()
        require(lines[0] == "---" and "---" in lines[1:], f"Missing header in {path}")
        meta = yaml.safe_load("\n".join(lines[1:lines.index("---", 1)]))
        require(meta["name"] == skill and isinstance(meta["description"], str)
                and meta["description"].strip(), f"Invalid metadata in {path}")
        skills[skill] = dict(path=folder.relative_to(ROOT).as_posix(), bundle=bundle,
                             description=" ".join(meta["description"].split()),
                             explicit_only=meta.get("disable-model-invocation") is True)

    for name in bundles:
        folder = ROOT / name
        manifest = read(folder / "bundle.yaml")
        require(manifest["name"] == name, f"Wrong bundle name in {folder}")
        direct = {p.name for p in (folder / "skills").iterdir() if p.is_dir()}
        require(direct and unique(manifest["skills"], name) == direct, f"Check direct skills in {name}")
        entry = manifest["entrypoint"]
        require(entry is None or entry in direct, f"Unknown entrypoint in {name}")
        for skill in manifest["skills"]:
            add(skill, folder / "skills" / skill, name)
        required = unique(manifest["dependencies"], name)
        optional = unique(manifest.get("optional_dependencies", []), name)
        require((required | optional) <= found - {name} and not (required & optional),
                f"Invalid dependency in {name}")
        graph[name] = required
        manifests[name] = manifest

    for skill in standalone:
        add(skill, ROOT / skill, None)
    acyclic(graph, "Required bundle")
    # Keep the portable Humanizer entrypoint in sync with the intact vendor package.
    portable, vendor = ROOT / skills["humanizer"]["path"], ROOT / "vendor/humanizer"
    for relative in ("SKILL.md", "LICENSE", "agents/openai.yaml"):
        require((portable / relative).read_bytes() == (vendor / relative).read_bytes(),
                f"Humanizer portable copy differs: {relative}")
    require((vendor / "SKILL.md").read_bytes() == (vendor / "skills/humanizer/SKILL.md").read_bytes(),
            "Humanizer vendor mirror differs")
    metadata = read(ROOT / "capabilities.yaml")["skills"]
    require(set(metadata) == set(skills), "Capabilities must cover exactly all active skills")
    activation_graph = {}
    for name, entry in metadata.items():
        require(set(entry) <= {"use_when", "avoid_when", "access", *RELATIONS},
                f"Unknown capability field: {name}")
        for key in ("use_when", "avoid_when", "access"):
            require(isinstance(entry.get(key), str) and entry[key].strip(), f"Missing {key}: {name}")
        refs = []
        for key in RELATIONS:
            targets = unique(entry.get(key, []), f"{name}.{key}")
            require(targets <= skills.keys() - {name}, f"Unknown/self relation in {name}.{key}")
            refs.extend(targets)
        require(len(refs) == len(set(refs)), f"Duplicated relationship: {name}")
        skills[name].update(entry)
        # Required dependencies and coordinator delegation cannot recurse.
        activation_graph[name] = entry.get("required", []) + entry.get("delegates", [])
    acyclic(activation_graph, "Activation")
    return manifests, skills


def resolve_profiles(manifests, skills):
    profiles = {}
    for path in sorted((ROOT / "profiles").glob("*.yaml")):
        data = read(path)
        require(set(data) <= {"version", "all", "bundles", "skills", "exclude"}, f"Unknown profile key: {path}")
        require(isinstance(data.get("all", False), bool), f"Invalid all: {path}")
        bundles = unique(data.get("bundles", []), str(path))
        explicit = unique(data.get("skills", []), str(path))
        exclude = unique(data.get("exclude", []), str(path))
        require(bundles <= manifests.keys() and (explicit | exclude) <= skills.keys(),
                f"Unknown profile selection: {path}")
        require(not (explicit & exclude) and "skill-hub" not in exclude, f"Conflicting profile: {path}")
        selected = set(skills) if data.get("all") else {"skill-hub"} | explicit
        seen = set()
        def include(bundle):
            if bundle not in seen:
                seen.add(bundle)
                selected.update(manifests[bundle]["skills"])
                for dep in manifests[bundle]["dependencies"]:
                    include(dep)
        for bundle in bundles:
            include(bundle)
        required_bundle_skills = {s for b in seen for d in manifests[b]["dependencies"]
                                  for s in manifests[d]["skills"]}
        require(not (required_bundle_skills & exclude), f"Excluded required bundle skill: {path}")
        require(exclude <= selected, f"Exclude outside selected skills: {path}")
        selected -= exclude
        queue = list(selected)
        while queue:
            for dep in skills[queue.pop()].get("required", []):
                require(dep not in exclude, f"Excluded required skill: {path}")
                if dep not in selected:
                    selected.add(dep)
                    queue.append(dep)
        profiles[path.stem] = sorted(selected)
    require(set(profiles.get("full", [])) == skills.keys(), "Full must include all skills")
    require(profiles.get("hub-only") == ["skill-hub"], "Hub-only must contain only the Hub")
    return profiles


def table_cell(text):
    return text.replace("|", "\\|").replace("\n", " ")


def attribution(skills):
    data = read(ROOT / "provenance.yaml", version=1)
    sources, entries = data["sources"], data["skills"]
    require(set(data) == {"version", "sources", "skills"}, "Unknown provenance fields")
    require(set(entries) == set(skills), "Provenance must cover exactly all active skills")
    for name, source in sources.items():
        require(set(source) == {"repository", "revision", "license", "evidence"},
                f"Invalid provenance source fields: {name}")
        for key, value in source.items():
            require(isinstance(value, str) and value.strip(), f"Missing {key}: {name}")
        revision = source["revision"]
        require(revision == "unknown" or (len(revision) == 40 and
                all(c in "0123456789abcdef" for c in revision)), f"Invalid source revision: {name}")
        require(source["repository"].startswith("https://github.com/"),
                f"Expected GitHub source repository: {name}")
    referenced = set()
    for name, item in entries.items():
        require(set(item) == {"kind", "sources", "notices", "note"},
                f"Invalid provenance entry fields: {name}")
        require(item["kind"] in {"local", "inspired", "adapted", "vendored"},
                f"Invalid provenance kind: {name}")
        refs = unique(item["sources"], f"{name}.sources")
        require(refs <= sources.keys(), f"Unknown provenance source: {name}")
        require(bool(refs) == (item["kind"] != "local"), f"Missing or unexpected source: {name}")
        referenced.update(refs)
        notices = unique(item["notices"], f"{name}.notices")
        folder = ROOT / skills[name]["path"]
        local_notices = {p.relative_to(ROOT).as_posix()
                         for pattern in ("LICENSE*", "NOTICE*", "COPYING*")
                         for p in folder.glob(pattern) if p.is_file()}
        require(local_notices <= notices, f"Unregistered local notice: {name}")
        for notice in notices:
            path = ROOT / notice
            require(not Path(notice).is_absolute() and path.resolve().is_relative_to(ROOT)
                    and path.is_file(), f"Missing or unsafe notice: {notice}")
        require(isinstance(item["note"], str) and item["note"].strip(),
                f"Missing provenance note: {name}")
    require(referenced == sources.keys(), "Unused provenance sources")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for source in sources.values():
        require(source["repository"] in readme,
                f"Missing README acknowledgment: {source['repository']}")
    result = "<!-- Generated by scripts/validate-catalog.py --generate. Do not edit. -->\n"
    result += """# Attributions

My Skills is maintained by [Jhonatan Morais (getJv)](https://github.com/getJv).
It began with Fabio Akita's collection and now has its own catalog, workflows
and maintenance process. Project maintenance is distinct from copyright in
third-party material.

This ledger records known active skill ancestry, based on the reviewed
repository history and pinned sources. The labels describe how a source was
used, not a legal determination. Local means no external skill material was
identified; inspired means a locally written workflow informed by a source;
adapted means inherited or modified material; vendored means an upstream
package or prompt retained. References to product documentation alone do not
constitute skill imports.

License descriptions distinguish preserved notices, reviewed declarations
and unconfirmed terms. Acknowledgment is not a substitute for permission.
In particular, the original Akita revisions have no confirmed root license;
the rights to redistribute inherited material need follow-up. This file
does not grant a collection-wide license or replace upstream notices.
A revision marked unknown is historical ancestry, not a verified snapshot.

See [review history](docs/index-review.md) and [proposals](docs/proposals/)
for rejected or pending candidates, including Matt Pocock's skills, which are
not treated as active imports without implementation evidence.

## Sources

| Source | Revision | License evidence | Review evidence |
| --- | --- | --- | --- |
"""
    for name, source in sources.items():
        repo, rev = source["repository"], source["revision"]
        pinned = f"[`{rev[:12]}`]({repo}/tree/{rev})" if rev != "unknown" else "unknown"
        result += (f"| [{name}]({repo}) | {pinned} | {table_cell(source['license'])}"
                   f" | {table_cell(source['evidence'])} |\n")
    result += "\n## Active skills\n\n| Skill | Origin | Sources | Local notices | Notes |\n| --- | --- | --- | --- | --- |\n"
    for name, item in entries.items():
        refs = ", ".join(item["sources"]) or "—"
        notices = ", ".join(f"[{Path(p).name}]({p})" for p in item["notices"]) or "—"
        result += (f"| [`{name}`]({skills[name]['path']}/SKILL.md) | {item['kind']} | "
                   f"{refs} | {notices} | {table_cell(item['note'])} |\n")
    return result


def generated(manifests, skills, profiles):
    header = "<!-- Generated by scripts/validate-catalog.py --generate. Do not edit. -->\n"
    hub = header + "# Capability index\n\n"
    hub += "Paths are relative to the trusted collection root. Access notes are descriptive, not permissions.\n\n"
    handbook = header + "# Skills handbook\n\nStart with the intent column. Every profile includes the Hub. See [installation](installation.md).\n\n"
    handbook += "| Profile | Installed skills |\n| --- | ---: |\n"
    for name, items in profiles.items():
        handbook += f"| {name} | {len(items)} |\n"
    for bundle in [None, *manifests]:
        heading = bundle or "Standalone"
        hub += f"## {heading}\n\n"
        handbook += f"\n## {heading}\n\n| Skill | When to use | Avoid | Access |\n| --- | --- | --- | --- |\n"
        for name, s in skills.items():
            if s["bundle"] != bundle:
                continue
            hub += f"- **{name}** — {s['use_when']}. Avoid: {s['avoid_when']}. Access: {s['access']}. Path: `{s['path']}/SKILL.md`."
            if s["explicit_only"]:
                hub += " Explicit-only frontmatter."
            for rel in RELATIONS:
                if s.get(rel):
                    hub += f" {rel}: {', '.join(s[rel])}."
            hub += "\n"
            handbook += f"| [`{name}`](../{s['path']}/SKILL.md) | {table_cell(s['use_when'])} | {table_cell(s['avoid_when'])} | {table_cell(s['access'])} |\n"
        hub += "\n"
    # The installer needs only a small machine-readable selection index.
    install = dict(version=2, skills={n: s["path"] for n, s in sorted(skills.items())}, profiles=profiles)
    return {
        ROOT / "skill-hub/references/capabilities.md": hub,
        ROOT / "docs/skills-handbook.md": handbook,
        ROOT / "ATTRIBUTIONS.md": attribution(skills),
        ROOT / "skill-hub/references/install-index.json": json.dumps(install, indent=2, sort_keys=True) + "\n",
    }


def validate(generate=False, profile=None):
    manifests, skills = inventory()
    profiles = resolve_profiles(manifests, skills)
    validate_scripts(skills)
    for path, expected in generated(manifests, skills, profiles).items():
        if generate:
            path.write_text(expected, encoding="utf-8")
        else:
            require(path.is_file() and path.read_text(encoding="utf-8") == expected,
                    f"Stale generated index: {path.relative_to(ROOT)}; run --generate")
    if profile is not None:
        require(profile in profiles, f"Unknown profile: {profile}")
        for skill in profiles[profile]:
            print(skills[skill]["path"])
    else:
        print(f"Validated {len(manifests)} bundles, {len(skills)} skills and {len(profiles)} profiles")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--generate", action="store_true", help="Regenerate Hub and handbook after validation")
    group.add_argument("--list", metavar="PROFILE", help="List validated relative skill directories")
    args = parser.parse_args()
    try:
        validate(args.generate, args.list)
    except (ValueError, KeyError, OSError, yaml.YAMLError) as exc:
        parser.exit(1, f"Catalog error: {exc}\n")
