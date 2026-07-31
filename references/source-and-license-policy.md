# Source and license policy

## Core rule

Architecture is an idea; expression and curated knowledge may be protected. Learn from patterns, but write original instructions, examples, templates, and documentation.

## Source classes

| Class | Examples | Default handling |
|---|---|---|
| User-owned | private notes, interviews, internal methods | Use only within the authorized scope; record as user-provided |
| Public permissive | MIT, Apache-2.0, CC BY | Reuse only under the license and preserve required notices |
| Public restricted | CC BY-NC, no-derivatives, source-available | Do not assume commercial redistribution rights |
| Unknown | webpage or repository with no clear license | Treat as reference-only; do not copy substantive content |
| Generated | original synthesis produced during the project | Mark as generated and retain links to supporting sources |

## Required source fields

Every source registry entry should contain:

- `id`: stable identifier used by atoms and cases;
- `title`;
- `source_type`;
- `location`;
- `license`;
- `owner`;
- `allowed_use`;
- `notes`.

Do not store secrets or private access tokens in the registry.

## Distillation rules

- Preserve claims and provenance, not source formatting.
- Separate quotations from paraphrases.
- Keep quotations short and only when necessary.
- Mark inference as inference.
- Do not create facts to fill structural gaps.
- If intended distribution conflicts with a source license, exclude the source or request a license.

## Reference-repository rule

When a user says “make it like repository X”:

1. inspect X's current structure and license;
2. list the abstract patterns worth borrowing;
3. create original names, wording, templates, and implementations;
4. record X as architectural inspiration when appropriate;
5. avoid copying its knowledge base or branded method unless permitted.
