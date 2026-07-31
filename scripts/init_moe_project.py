#!/usr/bin/env python3
"""Create an original project-level router-and-experts skill repository."""

from __future__ import annotations

import argparse
import json
import re
import shutil
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LICENSES = {"MIT", "Apache-2.0", "CC-BY-4.0", "Proprietary"}


def fail(message: str) -> None:
    raise ValueError(message)


def require_text(data: dict, key: str) -> str:
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        fail(f"{key} must be a non-empty string")
    return value.strip()


def require_string_list(data: dict, key: str, owner: str) -> list[str]:
    value = data.get(key)
    if not isinstance(value, list) or not value:
        fail(f"{owner}.{key} must be a non-empty array")
    if any(not isinstance(item, str) or not item.strip() for item in value):
        fail(f"{owner}.{key} must contain only non-empty strings")
    return [item.strip() for item in value]


def validate_manifest(data: dict) -> dict:
    if not isinstance(data, dict):
        fail("manifest root must be an object")

    project_name = require_text(data, "project_name")
    if not NAME_RE.fullmatch(project_name):
        fail("project_name must use lowercase kebab-case")

    require_text(data, "display_name")
    require_text(data, "description")
    require_text(data, "author")
    license_name = require_text(data, "license")
    if license_name not in LICENSES:
        fail(f"license must be one of: {', '.join(sorted(LICENSES))}")

    experts = data.get("experts")
    if not isinstance(experts, list) or len(experts) < 2:
        fail("experts must contain at least two entries")

    seen: set[str] = set()
    for index, expert in enumerate(experts):
        owner = f"experts[{index}]"
        if not isinstance(expert, dict):
            fail(f"{owner} must be an object")
        expert_id = require_text(expert, "id")
        if not NAME_RE.fullmatch(expert_id):
            fail(f"{owner}.id must use lowercase kebab-case")
        if expert_id in seen:
            fail(f"duplicate expert id: {expert_id}")
        seen.add(expert_id)
        require_text(expert, "name")
        require_text(expert, "description")
        require_string_list(expert, "triggers", owner)
        require_string_list(expert, "deliverables", owner)

    sources = data.get("sources", [])
    if not isinstance(sources, list):
        fail("sources must be an array")
    return data


def yaml_block(text: str, indent: int = 2) -> str:
    padding = " " * indent
    return "|\n" + "\n".join(f"{padding}{line}" for line in text.splitlines())


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def license_text(name: str, author: str) -> str:
    if name == "MIT":
        return f"""MIT License

Copyright (c) {author}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
"""
    return (
        f"License identifier: {name}\n\n"
        "Replace this notice with the complete, reviewed license text before distribution.\n"
        f"Rights holder: {author}\n"
    )


def router_skill(data: dict) -> str:
    project = data["project_name"]
    rows = []
    for expert in data["experts"]:
        triggers = "、".join(expert["triggers"])
        rows.append(
            f"| {expert['name']} | `{project}-{expert['id']}` | "
            f"{expert['description']} | {triggers} |"
        )
    table = "\n".join(rows)
    return f"""---
name: {project}
description: {yaml_block(data['description'])}
---

# {data['display_name']}

This is the main router. Read the current conversation first, select one
specialist for the current task, and explain the handoff in one sentence.

## Expert map

| Expert | Skill | Owned job | Trigger signals |
|---|---|---|---|
{table}

## Routing workflow

1. Reuse goals, materials, constraints, and prior results already in context.
2. Select one specialist whose owned job matches the user's current outcome.
3. If two specialists remain equally plausible, ask one decisive question.
4. Execute that specialist's workflow; do not make the user repeat context.
5. Re-evaluate after the result if the user wants to continue.

## Boundaries

- Do not perform every specialist job inside this router.
- Do not prescribe a fixed expert chain in advance.
- Do not invent source-backed claims when the knowledge assets are incomplete.
- Read `knowledge/sources.jsonl` before using imported domain material.

## Source grounding

TODO(source-grounding): Add domain-specific routing examples supported by the
registered materials.
"""


def expert_skill(data: dict, expert: dict) -> str:
    skill_name = f"{data['project_name']}-{expert['id']}"
    triggers = ", ".join(expert["triggers"])
    deliverables = "\n".join(f"- {item}" for item in expert["deliverables"])
    return f"""---
name: {skill_name}
description: {yaml_block(expert['description'] + " Use when the user mentions: " + triggers + ".")}
---

# {expert['name']}

Own this job: {expert['description']}

## Context

Read the current conversation and relevant files before asking for more input.
Read `../../knowledge/skill-packs/{expert['id']}.md` when domain guidance is
needed. Trace knowledge claims to IDs in `../../knowledge/sources.jsonl`.

## Workflow

1. Identify the user's intended result and the evidence already available.
2. Apply the source-grounded method in the skill pack.
3. Distinguish facts, user claims, and inference.
4. Produce the smallest complete deliverable.
5. State material gaps instead of fabricating evidence.
6. Return control to the main router when the user asks what to do next.

## Deliverables

{deliverables}

## Boundaries

TODO(source-grounding): Define domain-specific exclusions, decision rules, and
output examples from the registered materials.
"""


def architecture_doc(data: dict) -> str:
    entries = "\n".join(
        f"- `{data['project_name']}-{item['id']}`: {item['description']}"
        for item in data["experts"]
    )
    return f"""# Architecture

`{data['project_name']}` is the stable main entry point. It routes one current
task to one specialist:

{entries}

Shared knowledge lives outside the skills so specialists can evolve without
duplicating sources. `knowledge/sources.jsonl` is the provenance system of
record. Atoms and cases cite source IDs.

Routing is dynamic. A specialist result may suggest a possible next expert,
but the router re-evaluates from the latest context instead of enforcing a
fixed chain.
"""


def readme(data: dict) -> str:
    expert_rows = "\n".join(
        f"| `{data['project_name']}-{item['id']}` | {item['description']} |"
        for item in data["experts"]
    )
    return f"""# {data['display_name']}

{data['description']}

## Start

Invoke `/{data['project_name']}` and describe the real task. The main skill
selects one specialist from the current context.

## Experts

| Skill | Responsibility |
|---|---|
{expert_rows}

## Repository

- `skills/`: main router and specialist workflows.
- `knowledge/`: sources, atoms, cases, glossary, and specialist skill packs.
- `docs/architecture.md`: responsibility and data-flow boundaries.
- `tools/validate_project.py`: structural validation.

## Validate

```bash
python3 tools/validate_project.py .
```

Before distribution, replace all `TODO(source-grounding)` markers with
evidence-backed domain instructions and review the license notice.
"""


def create_project(data: dict, output_parent: Path) -> Path:
    project = output_parent / data["project_name"]
    if project.exists():
        fail(f"refusing to overwrite existing path: {project}")
    project.mkdir(parents=True)

    write(project / "README.md", readme(data))
    write(project / "AGENTS.md", (
        "# Project instructions\n\n"
        "Preserve the main-router/specialist boundary. Ground domain claims in "
        "`knowledge/sources.jsonl`. Update `docs/architecture.md` when skills "
        "or responsibilities change. Run `python3 tools/validate_project.py .` "
        "after structural edits.\n"
    ))
    write(project / "VERSION", "0.1.0")
    write(project / "LICENSE", license_text(data["license"], data["author"]))
    write(project / "project.json", json.dumps(data, ensure_ascii=False, indent=2))
    write(project / ".gitignore", "dist/\n__pycache__/\n.DS_Store\n")
    write(project / "skills" / data["project_name"] / "SKILL.md", router_skill(data))

    for expert in data["experts"]:
        write(
            project / "skills" / f"{data['project_name']}-{expert['id']}" / "SKILL.md",
            expert_skill(data, expert),
        )
        write(
            project / "knowledge" / "skill-packs" / f"{expert['id']}.md",
            f"# {expert['name']} knowledge pack\n\n"
            "TODO(source-grounding): Distill only the methods, constraints, and "
            "examples this expert needs. Cite source IDs.\n",
        )

    source_lines = [json.dumps(item, ensure_ascii=False) for item in data.get("sources", [])]
    write(project / "knowledge" / "sources.jsonl", "\n".join(source_lines))
    write(project / "knowledge" / "atoms" / "atoms.jsonl", "")
    write(project / "knowledge" / "cases" / "cases.jsonl", "")
    write(
        project / "knowledge" / "glossary.md",
        "# Glossary\n\nTODO(source-grounding): Define domain terms that affect decisions.\n",
    )
    write(project / "docs" / "architecture.md", architecture_doc(data))
    (project / "tools").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(Path(__file__).with_name("validate_moe_project.py"), project / "tools" / "validate_project.py")
    return project


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path, help="Output parent directory")
    args = parser.parse_args()

    data = validate_manifest(json.loads(args.manifest.read_text(encoding="utf-8")))
    project = create_project(data, args.output.resolve())
    print(project)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
