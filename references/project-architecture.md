# Project architecture

## Recommended shape

```text
project/
├── README.md
├── AGENTS.md
├── VERSION
├── LICENSE
├── project.json
├── skills/
│   ├── <project>/SKILL.md
│   └── <project>-<expert>/SKILL.md
├── knowledge/
│   ├── sources.jsonl
│   ├── atoms/atoms.jsonl
│   ├── cases/cases.jsonl
│   ├── glossary.md
│   └── skill-packs/<expert>.md
├── docs/architecture.md
└── tools/validate_project.py
```

## Responsibility boundaries

### Main router

The main router is the only entry users need to remember. It:

1. reads the current conversation and available materials;
2. distinguishes onboarding, pre-task routing, and post-task navigation;
3. selects one specialist for the current step;
4. explains the selection briefly;
5. returns to routing after a specialist result when the user wants to continue.

It does not contain the full domain method, generate every deliverable, or prescribe a default multi-step chain.

### Specialist skills

Each specialist owns one coherent outcome. Two specialists may read the same knowledge assets, but should not have the same default trigger and output.

Use a tie-break rule when adjacent experts overlap:

```text
If the user asks whether the offer is viable, use offer-diagnosis.
If viability is accepted and the user asks how to present it, use offer-copy.
```

### Shared knowledge

- Skill packs contain methods needed by one specialist.
- Atoms contain small reusable claims or procedures.
- Cases preserve context, action, outcome, and lesson.
- The glossary fixes domain-specific meanings.
- The source registry is the provenance and rights system of record.

## Routing principles

- Choose one expert per turn.
- Route from evidence in the current context.
- Ask at most one decisive question when routing is genuinely ambiguous.
- Re-evaluate after each result; do not hard-code a long chain.
- Let explicit user intent override a default recommendation.
- Keep onboarding user-facing; do not make users memorize the expert catalog.

## Naming

- Repository and skill identifiers use lowercase kebab-case.
- The main skill normally matches the repository identifier.
- Specialists use `<project>-<expert>`.
- Human-facing titles may preserve capitalization such as “MOE”.
