---
name: moe-skill-creator
description: Build or refactor project-level Agent Skill repositories that use one main router plus multiple specialist skills and shared knowledge assets. Use this skill whenever the user wants a dbskill-like skill project, a multi-skill repository, a methodology or expert knowledge system turned into reusable skills, a router-and-experts architecture, or mentions MOE Skill Creator / MOE-skill-creator. Do not use it for a single narrow SKILL.md that has no shared knowledge or routing needs.
---

# MOE Skill Creator

Turn a body of expertise into a maintainable project, not one oversized prompt.

MOE here means a practical mixture of experts:

- one main skill understands the request and selects the next specialist;
- each specialist owns one clear job and produces a concrete result;
- shared knowledge assets preserve sources, cases, concepts, and reusable atoms;
- deterministic tools scaffold and validate the repository.

## Choose the right scope

Use a project-level MOE repository when at least two of these are true:

- the domain contains three or more independently useful capabilities;
- different tasks need materially different instructions or output contracts;
- several skills share the same source material, concepts, or examples;
- users need one simple entry point without knowing every specialist;
- the knowledge base will grow and needs provenance or license tracking.

If the request is one narrow transformation with one output contract, create a normal single skill instead. Explain this recommendation rather than manufacturing experts.

## Workflow

### 1. Inspect the real context

Read the user's materials, existing repository, examples, and current skill conventions before designing anything. Reuse validated facts from the conversation and avoid asking for information that can be discovered locally.

Identify:

- intended users and recurring tasks;
- source materials and their formats;
- expected deliverables;
- capabilities that deserve separate specialists;
- shared concepts, cases, and evidence;
- target runtimes and installation paths;
- distribution and licensing constraints.

When the user has already supplied a clear goal, target repository, and execution authorization, proceed without adding a redundant approval gate. Pause only for a missing choice that would materially change the product or licensing.

### 2. Audit sources and rights

Read [references/source-and-license-policy.md](references/source-and-license-policy.md) before importing or adapting third-party material.

Record every material source in the manifest. A reference repository may inform architecture, but its instructions, knowledge, examples, and branded language must not be copied unless its license allows the intended use.

### 3. Design the expert map

Create the smallest useful set of specialists. Prefer 3–8 experts for an initial version.

For every expert, define:

- a stable kebab-case identifier;
- the job it owns;
- trigger signals;
- required inputs;
- output contract;
- what it must not do;
- shared knowledge it may read;
- likely next expert, expressed as a condition rather than a fixed chain.

Keep the router thin. It should interpret context, select one expert, and explain the handoff. It should not duplicate specialist instructions or pre-plan a long sequence.

Read [references/project-architecture.md](references/project-architecture.md) for boundaries and repository shape.

### 4. Create the project manifest

Read [references/manifest-schema.md](references/manifest-schema.md), then write a JSON manifest. Use facts grounded in the supplied materials; mark unresolved content as an explicit gap instead of inventing it.

Scaffold the repository:

```bash
python3 scripts/init_moe_project.py \
  --manifest /absolute/path/to/manifest.json \
  --output /absolute/path/to/output-parent
```

The command creates `<output-parent>/<project_name>/` and refuses to overwrite an existing directory.

### 5. Distill knowledge into maintainable layers

Populate the generated repository with progressive disclosure:

- `skills/`: operational instructions and output contracts;
- `knowledge/skill-packs/`: domain guidance needed by one specialist;
- `knowledge/atoms/atoms.jsonl`: small claims, heuristics, or procedures with source IDs;
- `knowledge/cases/cases.jsonl`: concrete situations, decisions, outcomes, and lessons;
- `knowledge/glossary.md`: terms whose meaning matters inside this domain;
- `knowledge/sources.jsonl`: provenance, rights, and permitted usage.

Do not turn raw documents into an undifferentiated dump. Every extracted unit should be useful to a named expert or omitted.

### 6. Make each skill executable

Replace scaffold placeholders with domain-grounded instructions. Each specialist skill must say:

- when it applies;
- what context to inspect first;
- the decision process;
- the exact or bounded output form;
- failure and uncertainty handling;
- how to hand control back to the router.

Bundle a script only when deterministic or repeated work benefits from it. Keep prose instructions flexible where judgment is part of the expertise.

### 7. Validate the project

Run both validators:

```bash
python3 scripts/validate_moe_project.py /absolute/path/to/project
python3 /root/.codex/skills/.system/skill-creator/scripts/quick_validate.py \
  /absolute/path/to/project/skills/<main-skill>
```

Validate every specialist with the available `quick_validate.py`. Fix errors before packaging or installation.

Test at least:

- a request that should route to each specialist;
- an ambiguous request where the router should ask one decisive question;
- a request that should stay with a single skill rather than start a fixed chain;
- source attribution and license handling;
- an incomplete-input path that reports gaps without fabricating evidence.

When independent subagents are prohibited or unavailable, run deterministic checks and inspect representative task paths inline. Do not claim an independent benchmark.

### 8. Deliver without surprising the user

Report:

- project path and main entry skill;
- expert map;
- source and license decisions;
- validation commands and results;
- installation or package location;
- any explicit gaps that remain.

Do not publish, upload, initialize a remote repository, or overwrite an installed skill unless the user requested that action.

## Quality bar

A finished MOE project should satisfy all of these:

- the router is simpler than the experts it routes to;
- every expert has one distinct responsibility;
- no two experts compete for the same default trigger without a tie-break rule;
- knowledge assets cite source IDs;
- third-party licensing is explicit;
- the repository can be understood from its README and architecture document;
- validators pass from a clean checkout;
- adding a future expert does not require rewriting unrelated experts.
