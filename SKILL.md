---
name: confluence-requirements-spec
description: Use when a user asks to turn rough or incremental product requirements into Confluence Wiki Markup, PRD, 需求定义, 需求文档, 验收标准, 用户故事, Jira拆分, 测试矩阵, or rules for permissions, search, deletion, visibility, state changes, tenants, project trees, groups, devices, images, screenshots, documents, Figma links; use when reviewing requirement documents or test cases and when local library-style knowledge should be retrieved or updated after final design/review conclusions.
---

# Confluence Requirements Spec

## Overview

Convert messy product requirements into a complete, readable Confluence Wiki Markup specification. The output should be ready for product, engineering, and QA review without relying on Codex-specific tools or syntax.

This skill is portable across agents. Claude, Codex, opencode, Hermes, and similar agents should follow the same `SKILL.md` instructions; if a platform does not auto-load skills, the user can provide this file as task guidance.
Load `references/compatibility.md` only when the user asks how to install, port, or run this skill across different agents.

## Operating Rules

- Output Confluence Wiki Markup, not Markdown, unless the user asks otherwise.
- Treat requests such as `优化需求`, `整理需求`, `需求定义`, `PRD`, `验收标准`, `用户故事`, `Jira拆分`, `交付版`, `完整版`, `Confluence格式`, `Wiki Markup`, `从截图/Figma/文档提取需求`, and `综合所有补充` as matching this skill.
- Preserve the user's business meaning. Do not silently change rules to make them cleaner.
- Separate existence, visibility, permission, searchability, and deletion when the requirement touches resources or trees.
- Use explicit roles and perspectives when behavior differs by user type.
- If the input is incomplete but usable, make reasonable assumptions and add a `待确认问题` section.
- Ask a clarification question only when the missing answer would change core behavior and no safe assumption exists.
- Keep the final answer as the document artifact first. Add short notes outside the artifact only if necessary.
- In chat, wrap the artifact in one `text` code block when copyability matters; the content inside the block must remain pure Confluence Wiki Markup.
- Automatically trigger the learning protocol when the user gives repeated corrections, expresses dissatisfaction, or asks to make the behavior reusable.
- When the requirement is provided through files, images, screenshots, Figma links, or external links, collect and extract source content before drafting.
- Before drafting, apply the minimum clarification gate. Ask only for missing information that would change core behavior; otherwise document assumptions under `待确认问题`.
- For design or review tasks, retrieve related local library notes before judging the requirement in isolation. Load `references/local-knowledge-library.md` when the current request is a requirement design, requirement review, test-case design, test-case review, or commented document review.
- After completing a design or review deliverable, automatically capture final reusable conclusions into the local knowledge library when the active environment allows writing. Use a library-catalog note, not a transcript dump.

## When Not To Use

Do not use this skill as the primary workflow when:

- the user only asks for translation, grammar polishing, or shortening text without needing a requirement spec;
- the user asks for implementation code, debugging, code review, database schema changes, or API development without a requirement-document deliverable;
- the user explicitly asks for Markdown, Word, PowerPoint, spreadsheet, mind map, or presentation output and does not ask for Confluence Wiki Markup;
- the user asks for marketing copy, release announcement copy, meeting minutes, or general writing unrelated to product requirements;
- the input is only a small UI label or message rewrite and does not require behavior rules, acceptance criteria, or traceability.

## Workflow

1. Identify all input sources: text, documents, spreadsheets, slides, PDFs, images, screenshots, Figma links, web links, or mixed materials.
2. If non-text sources are present, load `references/input-acquisition.md` and extract source content with the best available MCP, tool, skill, browser, OCR, or vision capability.
3. For design/review tasks, load `references/local-knowledge-library.md`, search local library notes for related modules, and pull only the 1-3 most relevant notes into context. Use them to check relationships, not to override the current source.
4. Apply the minimum clarification gate: identify the goal, actors, affected objects, core operations, success criteria, and explicit out-of-scope boundaries. Load `references/clarification-rubric.md` when the input is ambiguous or contradictory.
5. Identify the product domain, affected objects, roles, and target behavior. Load `references/domain-glossary.md` when the requirement mentions tenants, main users, member users, sub-admins, project trees, groups, projects, devices, private roots, permissions, or search visibility.
6. Extract atomic rules from the user's rough text and extracted source content. Split combined sentences into independent rules.
7. Normalize the rule model:
   - trigger or operation
   - precondition
   - actor or perspective
   - expected result
   - permission and visibility impact
   - cleanup or side effects
8. Resolve duplicated or conflicting wording. If a conflict remains, state it under `待确认问题`.
9. Load `references/confluence-wiki-markup-template.md` and `references/learned-rules.md` when producing the final document. If the required output shape is unclear, compare against the closest golden example in `examples/`: tenant/private-root/group-permission, Figma/screenshot extraction, approval/permission flow, or PRD/Jira split.
10. Load `references/output-modes-and-traceability.md` when the user asks for a standard/full/review/Jira/testing version, wants traceability, provides many source fragments, or repeatedly asks to combine all supplements.
11. Produce a full Confluence Wiki Markup document with sections scaled to the selected output mode.
12. Add `来源与依据` when the document uses files, images, screenshots, Figma, web links, or inferred source material.
13. Add `需求追踪矩阵` when the requirement is complex, source-heavy, repeatedly corrected, or explicitly asks to prove coverage from input to acceptance criteria.
14. Load `references/prd-extensions.md` when the user asks for user stories, edge cases, Jira tickets, release notes, rollout plans, or testing matrices.
15. Load `references/confluence-publishing.md` only when the user asks to create, update, publish, attach images to, or sync a Confluence page.
16. Load `references/confluence-macros.md` when the user asks for richer Confluence formatting, collapsible detail, warnings, status labels, or a publish-ready page.
17. Load `references/compatibility.md` only when the user asks about Claude, Codex, opencode, Hermes, Agent Skills portability, installation paths, or tool-adapter expectations.
18. Ensure acceptance criteria cover every non-obvious rule, especially permissions, search, deletion, empty-state behavior, and repeated operations.
19. Run `scripts/validate_confluence_spec.py` when local commands are available. Use `--require-source-evidence` when non-text sources informed the document, `--require-search-matrix` when search/filter visibility is part of the requirement, `--require-state-table` when object state conversion or lifecycle rules are present, and `--require-traceability-matrix` when the spec combines many source fragments or repeated corrections.
20. After the final user-facing artifact is complete, use `references/local-knowledge-library.md` to write a concise local library note with source artifacts, shelf path, core conclusions, cross-feature relationships, open questions, and reusable review heuristics. Skip or emit a pending note if writing is not allowed by the active platform.
21. If learning was triggered during the exchange, update the skill after correcting the user-facing artifact.

## Required Sections

Use these sections unless the user requests a different structure:

| Section | Purpose |
| --- | --- |
| `h1.` title | Name the requirement as a deliverable feature or rule set. |
| document-purpose panel | One short paragraph explaining why the document exists. |
| `h2. 背景` | Current behavior, problem, and goal. |
| `h2. 名词定义` | Roles, resources, states, and special terms. |
| `h2. 核心原则` | Stable principles that prevent misimplementation. |
| business rule sections | Display, permission, search, creation, deletion, conversion, cleanup, or state rules as needed. |
| `h2. 来源与依据` | Required when the spec uses documents, images, screenshots, Figma links, web links, or inferred source material. |
| `h2. 需求追踪矩阵` | Required when the spec combines many source fragments, repeated corrections, or needs proof that every major input has a corresponding rule and acceptance criterion. |
| state table | Required when resources can change type, ownership, visibility, or permission. |
| `h2. 验收标准` | Numbered, testable QA criteria. |
| `h2. 待确认问题` | Only include when there are unresolved decisions. |

## Rule Coverage Checklist

Before finalizing, check whether the document answers:

- Is the goal, actor, affected object, core operation, success criteria, and out-of-scope boundary clear enough to draft?
- Does a domain glossary apply, and have domain-specific terms been separated from generic object names?
- Who performs the action?
- Which user perspective is being described?
- What object is created, shown, hidden, updated, converted, deleted, or searched?
- Does the object still exist when hidden?
- What permissions are added, removed, or cleaned up?
- Does search follow the same visibility rules as the tree or list view?
- What happens when a group, folder, project, record, or collection becomes empty?
- What happens after deletion, re-invitation, restoration, or re-authorization?
- Can a converted object recover its old type or special behavior?
- What side effects affect child objects, related users, or devices?
- Which behavior should QA verify after refresh, reload, or repeated operation?
- Which source artifacts support each major rule, and where are source-derived assumptions uncertain?
- Can every important original input point be traced to a specification rule and at least one acceptance criterion?

## Automatic Learning Protocol

Trigger this protocol without waiting for a separate command when any of these happen while using this skill:

- the user corrects or rejects the same output two or more times;
- the user says the result is wrong, incomplete, unclear, not final, not deliverable, not Confluence format, not complete enough, or asks for another revision because of missing structure;
- the user uses correction phrases such as "不对", "不是这个意思", "漏了", "还不完整", "重新整理", "综合一下", "继续补充", "完整版", "最终版", "交付版", "格式不对", "还需要补充什么", or equivalent wording;
- the user adds "以后都这样", "记住", "写进 skill", "自动学习", "下次直接这样", "形成规范", "固化规则", or an equivalent instruction;
- the same missing requirement category appears across multiple corrections, such as permissions, search, visibility, deletion, state conversion, or acceptance criteria.

When triggered:

1. First produce the corrected user-facing Confluence document.
2. Extract only durable rules that should apply to future requirement conversions. Do not learn one-off business facts, secrets, credentials, private data, or project-specific constants.
3. Prefer appending concise rules to `references/learned-rules.md`. When local Python is available, use `scripts/record_learning.py` to write the entry with a stable rule id, trigger, rule, and reason.
4. Update `SKILL.md` only when the correction changes the general workflow, trigger behavior, or quality bar.
5. If a new rule replaces an older learned rule, mark the older rule as superseded instead of deleting it unless the user explicitly asks to remove it.
6. Do not learn customer names, account identifiers, credentials, URLs requiring private access, implementation secrets, or one-off product facts unless the user explicitly asks to store them as reusable glossary entries.
7. If the current agent cannot write files, output a small "Skill update patch" section containing the exact rule to add.
8. After updating, run the available skill validation command when the platform supports local commands.

Learning entries must be concise and include:

- stable rule id;
- date
- trigger pattern
- learned rule
- reason for learning
- destination or superseded rule, if relevant

## Confluence Wiki Markup Requirements

- Use `h1.`, `h2.`, and `h3.` headings.
- Use `{panel:title=...}` for document purpose or important notes.
- Use `|| header || header ||` tables for definitions, rule matrices, and acceptance criteria.
- Use numbered lists with `#` for ordered rules.
- Use `*` for unordered bullets.
- Use `#*` for nested bullets only when needed.
- Avoid Markdown-only syntax inside the artifact, such as `# Heading`, triple backticks, and Markdown tables.

## Quality Bar

The final document is acceptable only if:

- a developer can implement from it without reinterpreting major behavior;
- QA can turn the acceptance criteria into test cases;
- role-specific behavior is explicit;
- hidden versus deleted is not ambiguous;
- permission cleanup and search behavior are covered when relevant;
- repeated lifecycle operations do not create duplicate resources unless explicitly required.
