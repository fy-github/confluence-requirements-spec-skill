# Confluence Macro Reference

Use this reference only when the user asks for richer Confluence formatting, publish-ready layout, collapsible details, warnings, status labels, or page structure beyond plain Wiki Markup.

## Safe Macros

Prefer simple macros that are widely supported in Confluence Wiki Markup.

| Need | Macro | Notes |
| --- | --- | --- |
| Page navigation | `{toc}` | Use for long documents with many `h2.` sections. |
| Important note | `{info:title=...}` | Use for non-blocking context or assumptions. |
| Warning | `{warning:title=...}` | Use for destructive behavior, migration, permissions, or data loss risks. |
| Collapsible detail | `{expand:title=...}` | Use for long edge cases, source notes, or implementation details. |
| Code / raw text | `{code}` | Use sparingly; final requirement docs should mostly be readable prose and tables. |

## Usage Rules

- Do not use macros by default for simple copyable requirement docs.
- Use `{toc}` only for longer documents or publish-ready Confluence pages.
- Use `{warning}` for destructive operations such as delete, permission cleanup, migration, irreversible conversion, or data movement.
- Use `{expand}` for supporting material that should not interrupt the main requirement flow.
- Avoid plugin-specific macros unless the user confirms the Confluence site supports them.

## Examples

```text
{toc}

{warning:title=权限清理风险}
删除项目时会同步清理项目相关用户权限，测试需覆盖刷新、搜索和重新授权场景。
{warning}

{expand:title=来源材料摘要}
|| 来源 || 提取内容 || 置信度 || 备注 ||
| Figma frame A | 按钮文案和空状态。 | 高 | 可见 UI 文案。 |
{expand}
```
