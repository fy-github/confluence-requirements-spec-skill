# Confluence Wiki Markup Template

Use this template when converting rough product requirements into a deliverable Confluence Wiki Markup document. Adapt section names to the domain, but preserve the clarity pattern.

```text
h1. <需求标题>

{panel:title=文档目的|borderStyle=solid|borderColor=#ccc|titleBGColor=#f5f5f5|bgColor=#fff}
<用一小段说明本文档要明确什么规则、解决什么歧义、面向谁交付。>
{panel}

h2. 1. 背景

<描述当前行为、存在的问题、期望优化后的目标。>

该需求需要明确：

* <关键点 1>
* <关键点 2>
* <关键点 3>

h2. 2. 名词定义

|| 名词 || 定义 ||
| <角色或对象> | <定义> |
| <状态> | <定义> |

h2. 3. 核心原则

# <原则 1：例如“生成”和“显示”是两件事。>
# <原则 2：例如搜索必须遵循当前用户可见范围。>
# <原则 3：例如权限解除需要同步清理关联关系。>

h2. 4. <业务规则章节>

h3. 4.1 <视角或场景 A>

# <规则 1>
# <规则 2>
# <规则 3>

h3. 4.2 <视角或场景 B>

# <规则 1>
# <规则 2>

h2. 5. 权限规则

# <权限新增、删除、继承、恢复规则。>
# <权限变更后的可见性和操作权限。>
# <需要同步清理的权限关系。>

h2. 6. 搜索规则

搜索结果必须遵循当前用户在对应视图中的可见性和权限范围。

|| 场景 || 是否可见 || 是否可搜索到 ||
| <场景 1> | <是/否/按权限> | <是/否/按权限> |
| <场景 2> | <是/否/按权限> | <是/否/按权限> |

h2. 7. 删除 / 转换 / 清理规则

h3. 7.1 <对象 A> 删除条件

# <删除前置条件。>
# <删除后的数据处理。>
# <删除后的权限清理。>

h3. 7.2 <对象 B> 转换规则

# <触发转换的条件。>
# <转换后的对象属性。>
# <转换后是否能恢复原属性。>

h2. 8. 状态变化说明

|| 操作 || 对象属性变化 || 当前用户是否可见 || 其他影响 ||
| <操作 1> | <属性变化> | <可见性> | <副作用> |
| <操作 2> | <属性变化> | <可见性> | <副作用> |

h2. 9. 来源与依据

|| 来源 || 提取内容 || 置信度 || 备注 ||
| <来源材料，如用户文字 / 文档 / 截图 / Figma frame / 链接> | <提取出的关键规则或事实> | <高/中/低> | <事实、推断或待确认说明> |

h2. 10. 需求追踪矩阵

|| 原始输入点 || 规格条款 || 验收标准 || 状态 ||
| <用户原始描述 / 文档段落 / 图片区域 / Figma 节点> | <对应章节或规则> | <对应验收标准编号> | <已覆盖 / 待确认 / 冲突> |

h2. 11. 验收标准

|| 编号 || 验收点 ||
| 1 | <可测试验收点。> |
| 2 | <可测试验收点。> |
| 3 | <可测试验收点。> |

h2. 12. 待确认问题

|| 编号 || 问题 || 影响 ||
| 1 | <如无待确认问题，删除本章节。> | <影响范围> |
```

## Conversion Notes

- Rename sections to fit the requirement. For example, use `显示规则`, `搜索规则`, `删除规则`, `权限解除后的属性转换规则`, or `状态变化说明`.
- Include a state table when the same object may change from private to normal, draft to published, active to archived, bound to unbound, or visible to hidden.
- Include a search matrix when the requirement mentions tree views, lists, permissions, roles, tenants, projects, groups, folders, or ownership.
- Include `来源与依据` when requirements come from documents, images, screenshots, Figma links, web links, or any inferred source material. Delete it only for pure text requests where no source trace is useful.
- Include `需求追踪矩阵` when requirements combine many source fragments, repeated corrections, or need proof that each major input point maps to rules and acceptance criteria.
- Do not include `待确认问题` if there are no unresolved issues.
