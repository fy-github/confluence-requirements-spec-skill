# Confluence Requirements Spec Skill

`confluence-requirements-spec` is a reusable Codex/agent skill for turning rough product requirements into complete Confluence Wiki Markup specifications. It is designed for PRDs, requirement reviews, permissions and visibility rules, state transitions, acceptance criteria, Jira breakdowns, and test matrices.

The skill also supports a local "library catalog" workflow: before design or review, it can retrieve related local notes; after final output, it can capture reusable conclusions as searchable local knowledge so future reviews can cross-check adjacent features instead of guessing in isolation.

## What It Does

- Converts messy requirement notes into structured Confluence Wiki Markup.
- Separates existence, visibility, permission, searchability, deletion, migration, and audit behavior.
- Produces testable acceptance criteria and optional traceability matrices.
- Handles source inputs from documents, screenshots, images, Figma links, spreadsheets, PDFs, and web links when the host agent provides suitable tools.
- Reviews requirement documents and test cases with an emphasis on role-specific behavior, server-side permission enforcement, search/export leakage, deletion semantics, and repeated lifecycle operations.
- Maintains reusable local design knowledge using a library-style note format when the environment allows writing.

## Repository Layout

```text
.
├── SKILL.md
├── agents/
│   └── openai.yaml
├── examples/
│   ├── approval-permission-flow-*.md
│   ├── feature-prd-jira-split-*.md
│   ├── figma-screenshot-requirement-*.md
│   └── tenant-private-group-*.md
├── references/
│   ├── clarification-rubric.md
│   ├── compatibility.md
│   ├── confluence-macros.md
│   ├── confluence-publishing.md
│   ├── confluence-wiki-markup-template.md
│   ├── domain-glossary.md
│   ├── input-acquisition.md
│   ├── learned-rules.md
│   ├── local-knowledge-library.md
│   ├── output-modes-and-traceability.md
│   └── prd-extensions.md
└── scripts/
    ├── parse_figma_url.py
    ├── record_learning.py
    ├── test_parse_figma_url.py
    ├── test_validate_confluence_spec.py
    └── validate_confluence_spec.py
```

## Install

Copy this folder into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R confluence-requirements-spec-skill ~/.codex/skills/confluence-requirements-spec
```

Or clone it directly:

```bash
git clone https://github.com/fy-github/confluence-requirements-spec-skill.git ~/.codex/skills/confluence-requirements-spec
```

Restart or refresh your agent session so the skill metadata is discovered.

## Usage Examples

Use the skill by name in a prompt:

```text
Use $confluence-requirements-spec to turn this rough permission requirement into a Confluence PRD with acceptance criteria.
```

```text
Use $confluence-requirements-spec to review this requirement document and add comments for missing permission, search, deletion, and migration rules.
```

```text
Use $confluence-requirements-spec to create Jira tickets and a QA traceability matrix from these PRD notes.
```

## Local Knowledge Library

For design and review tasks, the skill can maintain local library-style notes. The intent is to store final reusable design conclusions, not chat transcripts or sensitive details.

The preferred note location is:

```text
~/.codex/memories/extensions/ad_hoc/notes/
```

If that location is unavailable, the skill falls back to a workspace-local `.requirements-knowledge/notes/` directory or emits a pending note for user approval, depending on host-agent policy.

Captured notes are structured like a library catalog:

- source artifacts
- final reviewed or designed outputs
- shelf path / module path
- core design conclusions
- cross-feature relationships
- open questions worth rechecking
- reusable review heuristics

## Validation

Run the bundled checks:

```bash
python3 scripts/test_validate_confluence_spec.py
python3 scripts/test_parse_figma_url.py
python3 -m py_compile scripts/*.py
```

Validate a generated Confluence Wiki Markup document:

```bash
python3 scripts/validate_confluence_spec.py path/to/spec.confluence.txt
python3 scripts/validate_confluence_spec.py --require-search-matrix --require-state-table --require-traceability-matrix path/to/spec.confluence.txt
```

## Privacy Notes

The skill is designed to avoid storing one-off secrets, credentials, customer identifiers, private URLs, or project-specific facts unless the user explicitly requests a reusable glossary entry. Review generated local library notes before sharing them publicly.

