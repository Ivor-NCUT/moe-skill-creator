# Manifest schema

`init_moe_project.py` accepts a UTF-8 JSON object.

## Minimal example

```json
{
  "project_name": "expert-workbench",
  "display_name": "Expert Workbench",
  "description": "Turn an expert method into routed, reusable workflows.",
  "author": "Your Name",
  "license": "MIT",
  "experts": [
    {
      "id": "diagnosis",
      "name": "Diagnosis",
      "description": "Diagnose the user's current problem and identify the highest-value constraint.",
      "triggers": ["diagnose", "stuck", "what is wrong"],
      "deliverables": ["diagnosis", "evidence", "next test"]
    },
    {
      "id": "plan",
      "name": "Plan",
      "description": "Turn an accepted diagnosis into a bounded execution plan.",
      "triggers": ["make a plan", "implementation steps"],
      "deliverables": ["scope", "ordered actions", "acceptance checks"]
    },
    {
      "id": "review",
      "name": "Review",
      "description": "Review completed work against the method and identify corrections.",
      "triggers": ["review this", "quality check"],
      "deliverables": ["findings", "priority fixes"]
    }
  ],
  "sources": [
    {
      "id": "user-method-v1",
      "title": "User method notes",
      "source_type": "user-provided",
      "location": "materials/method.md",
      "license": "private",
      "owner": "User",
      "allowed_use": "Use inside this project",
      "notes": ""
    }
  ]
}
```

## Validation rules

- `project_name`: lowercase kebab-case.
- `display_name`, `description`, `author`: non-empty strings.
- `license`: `MIT`, `Apache-2.0`, `CC-BY-4.0`, or `Proprietary`.
- `experts`: at least two entries; three or more is the normal MOE threshold.
- every expert `id`: lowercase kebab-case and unique.
- `description`: explains the owned job.
- `triggers` and `deliverables`: non-empty string arrays.
- `sources`: may be empty during initial scaffolding, but distribution should not proceed until real inputs are registered.

The scaffold deliberately contains `TODO(source-grounding)` markers. They identify work the Agent must finish from real materials; they are not permission to invent domain content.
