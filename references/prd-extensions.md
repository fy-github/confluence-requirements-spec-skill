# PRD Extensions

Use this reference when the user asks for deliverables beyond the main Confluence requirements definition.

## User Stories

Add this section when requested:

```text
h2. 用户故事

|| 编号 || 角色 || 我希望 || 以便于 || 验收点 ||
| US-1 | <角色> | <目标行为> | <业务价值> | <可测试结果> |
```

Rules:

- Keep stories user-value oriented, not implementation-task oriented.
- Use one actor and one goal per story.
- Link each story to at least one acceptance criterion when possible.

## Edge Cases

Add this section when risk, permissions, empty states, repeated operations, or state conversion exists:

```text
h2. 边界场景

|| 场景 || 前置条件 || 期望结果 || 验证方式 ||
| <场景> | <条件> | <结果> | <测试方法> |
```

Include edge cases for:

- empty states;
- repeated create/delete/invite/authorize operations;
- permission removal and restoration;
- hidden versus deleted states;
- search, filter, pagination, refresh, and reload;
- conflicting source materials.

## Jira / Task Breakdown

Add this section when the user asks for implementation splitting:

```text
h2. Jira 拆分建议

|| 任务 || 范围 || 输入 || 输出 || 验收标准 ||
| <任务名> | <模块/接口/UI/测试> | <依赖> | <交付物> | <完成标准> |
```

Rules:

- Split by independently testable behavior, not by arbitrary layers only.
- Include backend, frontend, permission model, data migration, and QA tasks only when relevant.
- Keep tasks traceable to requirement sections.

## Release / Rollout Notes

Add this section when behavior changes existing users or data:

```text
h2. 发布与回滚说明

|| 项目 || 说明 ||
| 数据兼容 | <是否需要迁移或清理历史数据> |
| 灰度策略 | <是否需要灰度、租户白名单或配置开关> |
| 回滚影响 | <回滚后数据/权限/显示规则如何处理> |
| 监控指标 | <需要观察的日志、事件或指标> |
```

Use this for permission, ownership, deletion, migration, billing, or tenant-wide behavior changes.
