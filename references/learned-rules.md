# Learned Rules

This file stores durable corrections learned while using `confluence-requirements-spec`. Load it with the Confluence template before producing a final requirements document.

Entry format:

`- LR-YYYYMMDD-NNN | status: active | date: YYYY-MM-DD | trigger: <pattern> | rule: <durable rule> | reason: <why learned> | supersedes: <optional rule id>`

## Active Rules

- LR-20260623-001 | status: active | date: 2026-06-23 | trigger: user wants reusable correction behavior | rule: When the user repeatedly corrects a requirements document or asks to remember the correction, automatically update this skill after producing the corrected artifact. Prefer adding durable output rules here; update `SKILL.md` only for workflow-level changes. | reason: requested automatic learning behavior
- LR-20260703-001 | status: active | date: 2026-07-03 | trigger: user asks for local knowledge base/library continuity after design or review | rule: After requirement design, requirement review, test-case design, or test-case review, retrieve related local library notes before judging the artifact and capture final reusable conclusions as a library-catalog note when writing is allowed. | reason: user wants future reviews to know related feature designs and reduce guessing

## Superseded Rules

None.
