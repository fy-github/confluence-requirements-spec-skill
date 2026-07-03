# Local Knowledge Library Protocol

Use this reference when the skill is designing or reviewing requirements, test cases, PRDs, or requirement documents and should reduce guessing by retrieving and updating local reusable context.

## Purpose

Maintain a local, searchable "library catalog" of final requirement-design conclusions. The library is not a transcript archive. It stores stable business design context, source links, module relationships, unresolved decisions, and reusable review heuristics so future requirement reviews can inspect adjacent features before judging a new document in isolation.

## Storage Target

Prefer the current platform's memory/ad-hoc notes store when it exists:

- `$CODEX_HOME/memories/extensions/ad_hoc/notes/`
- `~/.codex/memories/extensions/ad_hoc/notes/`

If no memory notes store exists, use a workspace-local fallback:

- `<workspace>/.requirements-knowledge/notes/`

If the active platform has a stricter memory-write policy, follow that policy. When direct writing is blocked, produce a pending library note as a local artifact or include the exact note content for the user to approve.

## Retrieval Before Drafting Or Reviewing

Before drafting or reviewing a requirement artifact:

1. Extract retrieval keywords from the current task:
   - product or project name
   - phase/version
   - module/page names
   - roles
   - affected objects
   - operations such as search, export, delete, invite, migrate, tenant switch, permission change, notification, deep link
2. Search the local library with `rg` across the notes directories above.
3. Open only the 1-3 most relevant notes.
4. Use retrieved context as relationship evidence, not as unquestioned truth:
   - verify against the current source document when cheap
   - mark memory-derived or library-derived assumptions when they may be stale
   - do not let older notes override explicit current requirements
5. In the review or output, cross-check the current artifact against retrieved related modules:
   - shared roles and permissions
   - shared tenant/project/user-group visibility
   - search/filter/export behavior
   - direct URL, deep link, and tenant switching behavior
   - historical migration and audit behavior
   - deletion, hiding, disabling, archiving, and cleanup behavior

## Automatic Capture After Final Output

After completing a requirement design, requirement review, test-case design, test-case review, PRD cleanup, or commented document review, create one library note automatically when writing is allowed.

Capture only final conclusions and reusable context. Do not capture:

- credentials, tokens, private account identifiers, customer secrets, or production URLs requiring private access
- raw long source excerpts
- tool logs or implementation scratch work
- one-off speculation that was not used in the final conclusion
- unresolved guesses unless clearly marked as open questions

## Note Naming

Use a timestamp plus concise slug:

`YYYY-MM-DDTHH-MM-SS+ZZZZ-<project-or-domain>-<module>-library.md`

Examples:

- `2026-07-03T16-00-11+0800-cloud-phase2-requirement-review-context.md`
- `2026-07-03T16-07-20+0800-cloud-phase2-testcase-design-library.md`

## Library Catalog Note Template

Use this structure unless a local memory extension requires another shape:

```text
# [ad-hoc note] <project/phase/module> 需求设计索引与关联关系

Date: <YYYY-MM-DD>

This note stores reusable requirement-design context from workspace `<workspace>`. Use it as a local library-style index for future requirement design, requirement review, test-case design, or test-case review so reviewers can find nearby materials first, then expand by relationship instead of guessing isolated cases.

## Library Index Entry

- Source artifacts:
  - `<path or link>`
- Final reviewed/design outputs:
  - `<path or link>`
- Related modules:
  - `<module/page/domain>`
- Suggested shelf path:
  - `<project>`
  - `<phase/version>`
  - `<business center>`
  - `<module/page group>`
  - `<operations/relations>`

## Core Design Conclusions

- `<stable rule>`
- `<stable rule>`

## Cross-Feature Relationships To Reuse

- `<relationship and when to pull it into future reviews>`
- `<relationship and when to pull it into future reviews>`

## Open Questions Worth Rechecking

- `<question>`
- `<question>`

## Reusable Review Heuristics

- `<heuristic>`
- `<heuristic>`
```

## Quality Bar For Captured Notes

A captured note is useful only if a future reviewer can:

- find the source and final reviewed artifact
- identify the module shelf path
- see the stable design rules without reading the whole source document
- understand which adjacent modules should be checked together
- see unresolved questions that may block future design
- reuse review heuristics without treating one-off business facts as universal rules
