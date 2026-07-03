# Output Modes and Traceability

Use this reference when the user asks for a specific document depth, repeatedly asks to combine supplements, or the requirement has many source fragments that need coverage proof.

## Output Modes

| Mode | Trigger phrases | Output behavior |
| --- | --- | --- |
| Standard spec | 默认, 需求定义, 整理需求, 优化需求, Confluence格式 | Produce the required Confluence Wiki Markup sections with clear rules and acceptance criteria. |
| Full PRD | 完整版, 交付版, PRD, 产品需求文档, 详细一点 | Add richer background, scope, role matrix, business process, edge cases, non-functional notes when relevant, and a traceability matrix. |
| Review version | 评审版, 给研发评审, 给测试评审, 可交付 | Emphasize ambiguity removal, source evidence, decision points, acceptance criteria, open questions, and implementation-impact notes. |
| Jira split | Jira拆分, 拆任务, user story, 用户故事, ticket | Load `references/prd-extensions.md`; add user stories, suggested ticket boundaries, dependencies, and acceptance criteria per ticket. |
| Testing matrix | 测试矩阵, 测试用例, QA, 验收标准 | Expand acceptance criteria into role/condition/result matrices and include negative/edge cases. |
| Patch refinement | 在原文基础上改, 只优化这段, 补充条款 | Preserve the existing structure as much as possible; only rewrite unclear or missing clauses. |

If no mode is explicit, use Standard spec. Upgrade to Full PRD when the request contains multiple roles, permissions, state transitions, deletion rules, source documents, screenshots, Figma, or repeated corrections.

## Requirement Traceability Matrix

Add `h2. 需求追踪矩阵` for complex, source-heavy, or repeatedly corrected requirements.

Recommended table:

```text
h2. 需求追踪矩阵

|| 原始输入点 || 规格条款 || 验收标准 || 状态 ||
| <用户原始描述 / 文档段落 / 图片区域 / Figma 节点> | <对应章节或规则> | <对应验收标准编号> | <已覆盖 / 待确认 / 冲突> |
```

Rules:

- Each major user-provided rule should map to at least one spec clause.
- Each non-obvious spec clause should map to at least one acceptance criterion.
- Mark contradictions as `冲突` and explain them in `待确认问题`.
- Do not paste sensitive source content verbatim when a short paraphrase is enough.
- For Figma or images, cite stable identifiers when available, such as frame name, node id, page name, screenshot filename, or visible region.

## Anti-Low-Quality Checks

Before finalizing, reject drafts that only polish wording without resolving product behavior.

The document must not:

- merge role-specific behavior into one vague sentence;
- omit search rules when visibility or permissions are involved;
- omit deletion and cleanup side effects when resources can be removed;
- treat hidden resources as deleted without saying so explicitly;
- ignore repeated operations such as refresh, re-invitation, restore permission, or re-delete;
- include acceptance criteria that cannot be tested.

## Learning Guardrails

When repeated corrections trigger automatic learning:

- Learn reusable document-conversion rules, not one-off product facts.
- Prefer learning missing categories, such as "always add search matrix for visibility requirements".
- Do not learn secrets, private identifiers, customer data, tokens, internal URLs, or access-controlled links.
- If a new rule replaces an old one, write the new rule with `supersedes` instead of silently deleting history.
