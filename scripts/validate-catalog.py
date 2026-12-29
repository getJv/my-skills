"""Validate direct skill discovery and bundle dependencies with PyYAML."""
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
    print(f"Validated {len(graph)} bundles and {len(seen)} skills")


if __name__ == "__main__":
    validate()
