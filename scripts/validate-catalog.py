"""Validate direct skill discovery and bundle dependencies with PyYAML."""
import hashlib
import os
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    require(data["version"] == 1, f"Unsupported version in {path}")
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
    entries = read(ROOT / "scripts/registry.yaml")["scripts"]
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
    print(f"Validated {len(entries)} script records including quarantine")


def validate():
    bundles = read(ROOT / "catalog.yaml")["bundles"]
    found = {p.name for p in ROOT.glob("bundle-*") if p.is_dir()}
    require(set(bundles) == found and len(bundles) == len(found),
            "Catalog and bundle directories differ or contain duplicates")
    graph = {}
    seen = set()
    for name in bundles:
        folder = ROOT / name
        manifest = read(folder / "bundle.yaml")
        require(manifest["name"] == name, f"Wrong bundle name in {folder}")
        skills = manifest["skills"]
        direct = {p.name for p in (folder / "skills").iterdir() if p.is_dir()}
        require(direct and set(skills) == direct and len(skills) == len(direct),
                f"Check direct skills in {name}")
        entry = manifest["entrypoint"]
        require(entry is None or entry in direct, f"Unknown entrypoint in {name}")
        for skill in skills:
            path = folder / "skills" / skill / "SKILL.md"
            lines = path.read_text(encoding="utf-8").splitlines()
            require(lines[0] == "---" and "---" in lines[1:], f"Missing header in {path}")
            meta = yaml.safe_load("\n".join(lines[1:lines.index("---", 1)]))
            require(meta["name"] == skill and meta["description"].strip(),
                    f"Invalid metadata in {path}")
            require(skill not in seen, f"Duplicate skill {skill}")
            seen.add(skill)
        deps = manifest["dependencies"] + manifest.get("optional_dependencies", [])
        require(set(deps) <= found, f"Unknown dependency in {name}")
        graph[name] = deps

    done = set()

    def visit(name, stack):
        require(name not in stack, "Cycle: " + " -> ".join(stack + [name]))
        if name not in done:
            for dep in graph[name]:
                visit(dep, stack + [name])
            done.add(name)

    for name in graph:
        visit(name, [])
    validate_scripts(seen)
    print(f"Validated {len(graph)} bundles and {len(seen)} skills")


if __name__ == "__main__":
    validate()
