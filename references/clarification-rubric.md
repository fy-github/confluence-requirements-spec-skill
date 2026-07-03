# Clarification Rubric

Use this reference when the requirement is too vague, contradictory, or missing core behavior. The default behavior is to keep momentum: ask only for blocking information and document non-blocking assumptions under `待确认问题`.

## Minimum Clarification Gate

Before drafting, check six items:

| Item | Blocking when missing? | Action |
| --- | --- | --- |
| Goal | Yes, if the desired outcome is unknown | Ask one concise question. |
| Actor / role | Yes, when permissions or views differ by user | Ask or infer from context and mark assumption. |
| Affected object | Yes, when multiple resources could be affected | Ask one concise question. |
| Core operation | Yes, when create/update/delete/search/display behavior is unclear | Ask or split into alternatives. |
| Success criteria | No, if behavior is otherwise clear | Draft acceptance criteria and mark assumptions. |
| Out-of-scope boundary | No, unless scope could explode | Add `不在范围` or `待确认问题`. |

## Ambiguity Types

| Type | Example | Handling |
| --- | --- | --- |
| Role ambiguity | "用户能看到" but multiple roles exist | Split by role or ask if role changes behavior. |
| State ambiguity | "删除" may mean hide, unlink, archive, or physical delete | Separate existence, visibility, permission, and deletion. |
| Source conflict | Screenshot differs from written rule | Prefer direct correction, then written rule, then design annotation, then visible UI; document conflict. |
| Scope ambiguity | Requirement implies backend, frontend, migration, and permissions | Draft core spec, add optional Jira breakdown if requested. |
| Repeated operation | Reinvite, reauthorize, restore, refresh, reload | Add lifecycle/state table and acceptance criteria. |

## Question Style

- Ask at most one blocking question at a time.
- Prefer a direct choice when choices are obvious.
- If the user asks for immediate output, draft with assumptions instead of stalling.
- Do not ask questions that can be answered from supplied files, images, Figma, MCP, browser, or existing source context.

## Assumption Wording

Use `待确认问题` for unresolved decisions:

```text
h2. 待确认问题

|| 编号 || 问题 || 影响 ||
| 1 | <具体待确认点> | <会影响的规则、接口、权限或验收标准> |
```
