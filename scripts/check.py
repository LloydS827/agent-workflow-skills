#!/usr/bin/env python3
"""Check repository structure, frontmatter, invocation policies, and links.

Use --baseline to compare against the historical V0.1 import snapshot.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None

ROOT = Path(__file__).resolve().parents[1]

BUCKETS = {
    "core": {
        "cav-paper-assistant",
        "cav-paper-note",
        "cav-ppt-creator",
        "cav-project-docs",
        "cav-skill-builder",
    },
    "upstream": {
        "code-review",
        "codebase-design",
        "diagnosing-bugs",
        "domain-modeling",
        "grill-with-docs",
        "grilling",
        "handoff",
        "improve-codebase-architecture",
        "prototype",
        "research",
        "retro",
        "setup-matt-pocock-skills",
        "tdd",
        "teach",
        "triage",
        "wayfinder",
        "writing-for-agents",
    },
    "boundary": {
        "implement",
        "implement-all",
        "simplify",
    },
    "notion": {
        "init-notion-project",
        "notion-workspace-rules",
        "to-notion",
        "to-pm",
    },
}

EXPLICIT = {
    "grill-with-docs",
    "handoff",
    "implement",
    "implement-all",
    "improve-codebase-architecture",
    "init-notion-project",
    "cav-project-docs",
    "retro",
    "setup-matt-pocock-skills",
    "simplify",
    "cav-skill-builder",
    "teach",
    "to-notion",
    "to-pm",
    "triage",
    "wayfinder",
}

IMPLICIT = {
    "code-review",
    "codebase-design",
    "diagnosing-bugs",
    "domain-modeling",
    "grilling",
    "notion-workspace-rules",
    "cav-paper-assistant",
    "cav-paper-note",
    "cav-ppt-creator",
    "prototype",
    "research",
    "tdd",
    "writing-for-agents",
}

EXPECTED = {name for names in BUCKETS.values() for name in names}
SKILL_TO_BUCKET = {name: bucket for bucket, names in BUCKETS.items() for name in names}
KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def prose_lines(source):
    """Yield Markdown lines outside fenced code blocks."""
    fence = None
    for line in source.splitlines():
        if fence:
            marker = line.strip()
            if marker.startswith(fence) and not marker.strip(fence[0]):
                fence = None
            continue
        opening = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if opening:
            fence = opening.group(1)
        else:
            yield line


def parse_yaml_strict(text, label):
    """Parse YAML strictly, rejecting duplicate keys and syntax errors."""
    if yaml is None:
        raise RuntimeError("PyYAML is required for strict frontmatter/YAML validation")

    class UniqueKeyLoader(yaml.SafeLoader):
        pass

    def construct_mapping(loader, node, deep=False):
        seen = set()
        mapping = {}
        for key_node, value_node in node.value:
            key = loader.construct_object(key_node, deep=deep)
            if key in seen:
                raise yaml.constructor.ConstructorError(
                    None, None, f"duplicate key {key!r} in {label}", key_node.start_mark
                )
            seen.add(key)
            mapping[key] = loader.construct_object(value_node, deep=deep)
        return mapping

    UniqueKeyLoader.add_constructor(
        yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, construct_mapping
    )
    return yaml.load(text, Loader=UniqueKeyLoader)


def extract_frontmatter(source):
    """Return raw YAML frontmatter block from a SKILL.md file, or None."""
    match = re.match(r"^---\r?\n(.*?)\r?\n---(?:\r?\n|$)", source, re.S)
    return match.group(1) if match else None


def check(root):
    root = root.resolve()
    errors = []

    if EXPLICIT & IMPLICIT:
        errors.append(f"internal config overlap: {sorted(EXPLICIT & IMPLICIT)}")
    if (EXPLICIT | IMPLICIT) != EXPECTED:
        errors.append("internal config mismatch between BUCKETS and EXPLICIT/IMPLICIT")

    skills_root = root / "skills"
    discovered = {}
    discovered_by_bucket = {bucket: set() for bucket in BUCKETS}

    for skill_md in sorted(skills_root.rglob("SKILL.md")):
        rel = skill_md.relative_to(skills_root)
        if len(rel.parts) != 3 or rel.parts[0] not in BUCKETS:
            errors.append(
                f"invalid skill location skills/{rel.as_posix()}: expected skills/<bucket>/<skill>/SKILL.md"
            )
            continue
        bucket, name = rel.parts[0], rel.parts[1]
        if name in discovered:
            errors.append(f"duplicate skill name across buckets: {name}")
            continue
        discovered[name] = (bucket, skill_md)
        discovered_by_bucket[bucket].add(name)

    for entry in sorted(skills_root.iterdir()):
        if entry.name == ".DS_Store":
            continue
        if not entry.is_dir() or entry.name not in BUCKETS:
            errors.append(f"unexpected top-level entry under skills/: {entry.name}")

    for bucket, expected_names in BUCKETS.items():
        actual_names = discovered_by_bucket[bucket]
        if actual_names != expected_names:
            errors.append(
                f"skills/{bucket}: missing {sorted(expected_names - actual_names)}, "
                f"unexpected {sorted(actual_names - expected_names)}"
            )
        bucket_readme = skills_root / bucket / "README.md"
        if not bucket_readme.is_file():
            errors.append(f"skills/{bucket}/README.md: missing bucket README")
        else:
            readme_text = bucket_readme.read_text(encoding="utf-8")
            bucket_indexed = set(re.findall(r"\]\(\./([^/]+)/SKILL\.md\)", readme_text))
            if bucket_indexed != expected_names:
                errors.append(
                    f"skills/{bucket}/README.md: missing {sorted(expected_names - bucket_indexed)}, "
                    f"unexpected {sorted(bucket_indexed - expected_names)}"
                )

    catalog = (root / "docs/skills.md").read_text(encoding="utf-8")
    doc_links = set(re.findall(r"\]\(\.\./skills/([^/]+)/([^/]+)/SKILL\.md\)", catalog))
    expected_pairs = {(SKILL_TO_BUCKET[name], name) for name in EXPECTED}
    if doc_links != expected_pairs:
        errors.append(
            f"docs/skills.md: missing {sorted(expected_pairs - doc_links)}, "
            f"unexpected {sorted(doc_links - expected_pairs)}"
        )

    readme = (root / "README.md").read_text(encoding="utf-8")
    heading = f"## 全部 {len(EXPECTED)} 项技能"
    catalog_section = readme.partition(heading + "\n")[2].split("\n## ", 1)[0]
    readme_links = set(re.findall(r"\]\(skills/([^/]+)/([^/]+)/SKILL\.md\)", catalog_section))
    if readme_links != expected_pairs:
        errors.append(
            f"README.md ({heading}): missing {sorted(expected_pairs - readme_links)}, "
            f"unexpected {sorted(readme_links - expected_pairs)}"
        )

    for name, (bucket, path) in sorted(discovered.items()):
        skill_dir = path.parent
        source = path.read_text(encoding="utf-8")
        raw_fm = extract_frontmatter(source)
        if raw_fm is None:
            errors.append(f"{bucket}/{name}: missing frontmatter")
            continue

        try:
            fm = parse_yaml_strict(raw_fm, f"{bucket}/{name}/SKILL.md")
        except Exception as exc:
            errors.append(f"{bucket}/{name}: invalid YAML frontmatter: {exc}")
            continue

        if not isinstance(fm, dict):
            errors.append(f"{bucket}/{name}: frontmatter must be a YAML mapping")
            continue

        fm_name = fm.get("name")
        if fm_name != name:
            errors.append(f"{bucket}/{name}: frontmatter name {fm_name!r} != directory name {name!r}")
        if not isinstance(fm_name, str) or not KEBAB_RE.match(fm_name):
            errors.append(f"{bucket}/{name}: skill name must be kebab-case")

        fm_desc = fm.get("description")
        if not isinstance(fm_desc, str) or not fm_desc.strip():
            errors.append(f"{bucket}/{name}: missing or empty description")

        dmi_present = "disable-model-invocation" in fm
        dmi = fm.get("disable-model-invocation")
        if name in EXPLICIT:
            if dmi is not True:
                errors.append(f"{bucket}/{name}: expected disable-model-invocation: true (boolean)")
        elif dmi_present and dmi is not False:
            errors.append(f"{bucket}/{name}: expected disable-model-invocation omitted or false")

        metadata = skill_dir / "agents/openai.yaml"
        if not metadata.is_file():
            errors.append(f"{bucket}/{name}: missing agents/openai.yaml")
        else:
            try:
                meta = parse_yaml_strict(
                    metadata.read_text(encoding="utf-8"),
                    f"{bucket}/{name}/agents/openai.yaml",
                )
            except Exception as exc:
                errors.append(f"{bucket}/{name}: invalid agents/openai.yaml: {exc}")
                meta = None

            if isinstance(meta, dict):
                interface = meta.get("interface")
                if not isinstance(interface, dict) or interface.get("display_name") != name:
                    errors.append(f"{bucket}/{name}: interface.display_name must match {name!r}")
                policy = meta.get("policy")
                if name in EXPLICIT:
                    if not isinstance(policy, dict) or policy.get("allow_implicit_invocation") is not False:
                        errors.append(f"{bucket}/{name}: expected policy.allow_implicit_invocation = false")
                else:
                    if policy is not None:
                        if not isinstance(policy, dict) or policy.get("allow_implicit_invocation") not in (None, True):
                            errors.append(f"{bucket}/{name}: expected policy.allow_implicit_invocation omitted or true")
            elif meta is not None:
                errors.append(f"{bucket}/{name}: agents/openai.yaml must be a YAML mapping")

        # Every skill directory must be self-contained: no markdown link may escape skill_dir.
        for md in sorted(skill_dir.rglob("*.md")):
            md_source = md.read_text(encoding="utf-8")
            for line in prose_lines(md_source):
                for target in re.findall(r"\]\(([^)]+)\)", line):
                    target_path = target.split("#", 1)[0]
                    if not target_path or re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target_path):
                        continue
                    resolved = (md.parent / target_path).resolve()
                    if skill_dir.resolve() not in resolved.parents and resolved != skill_dir.resolve():
                        errors.append(
                            f"{md.relative_to(root)}: skill link escapes self-contained directory: {target}"
                        )
                    elif not resolved.exists():
                        errors.append(f"{md.relative_to(root)}: missing reference: {target}")

    for path in sorted(root.rglob("*.md")):
        source = path.read_text(encoding="utf-8")
        for line in prose_lines(source):
            for target in re.findall(r"\]\(([^)]+)\)", line):
                target_path = target.split("#", 1)[0]
                if not target_path or re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target_path):
                    continue
                resolved = (path.parent / target_path).resolve()
                if root not in resolved.parents and resolved != root:
                    errors.append(f"{path.relative_to(root)}: reference escapes project: {target}")
                elif not resolved.exists():
                    errors.append(f"{path.relative_to(root)}: missing reference: {target}")
        if re.search(r"/Users/[^/\s]+/|https://(?:app\.)?notion\.(?:so|com)/", source):
            errors.append(f"{path.relative_to(root)}: review private path or Notion URL")

    return errors


def check_baseline(root):
    record = json.loads((root / "docs/source-baseline.json").read_text(encoding="utf-8"))
    expected = dict(record["sha256"])
    license_path = record["upstream"]["license_file"]
    expected[license_path] = record["upstream"]["license_sha256"]
    actual = {
        p.relative_to(root).as_posix()
        for p in (root / "skills").rglob("*")
        if p.is_file() and p.name != ".DS_Store" and "__pycache__" not in p.parts
    }
    if (root / license_path).is_file():
        actual.add(license_path)
    errors = [f"missing import file: {p}" for p in sorted(expected.keys() - actual)]
    errors.extend(f"added since import: {p}" for p in sorted(actual - expected.keys()))
    for name in sorted(actual & expected.keys()):
        if hashlib.sha256((root / name).read_bytes()).hexdigest() != expected[name]:
            errors.append(f"changed since import: {name}")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", action="store_true", help="also verify the historical import manifest")
    args = parser.parse_args()
    problems = check(ROOT)
    if args.baseline:
        problems.extend(check_baseline(ROOT))
    for problem in problems:
        print("ERROR:", problem)
    if problems:
        sys.exit(1)
    bucket_summary = ", ".join(f"{b}={len(s)}" for b, s in BUCKETS.items())
    print(
        f"PASS: {len(EXPECTED)} skills ({bucket_summary}), bucket READMEs, catalogs, "
        "strict YAML, invocation policies, self-contained links and privacy scan"
    )
    if args.baseline:
        print("PASS: imported skill files and upstream license match the SHA-256 manifest")
