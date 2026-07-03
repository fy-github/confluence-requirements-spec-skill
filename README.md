# Confluence Requirements Spec Skill

`confluence-requirements-spec` 是一个面向产品需求整理、需求评审和测试设计的 Agent Skill。它可以把零散的口头需求、PRD 草稿、截图、Figma 链接或需求文档整理成可交付的 Confluence Wiki Markup 规格说明，并补齐验收标准、追踪矩阵、权限/可见性/状态流转等关键规则。

这个 Skill 还内置了“本地知识库 / 图书馆目录”机制：在设计或评审前检索相关历史设计，在最终输出后沉淀可复用结论，帮助后续评审从关联模块出发，减少孤立判断和猜测。

## 适用场景

- 将粗略需求整理成 Confluence Wiki Markup PRD
- 评审需求文档，指出权限、搜索、删除、迁移、状态流转等缺口
- 根据需求生成验收标准、用户故事、Jira 拆分或测试矩阵
- 从截图、图片、文档、Figma 链接中抽取需求规则
- 梳理多角色、多租户、项目树、用户组、设备、权限和可见性规则
- 在多次修订后沉淀可复用的需求编写和评审规范

## 核心能力

- **结构化需求**：把零散输入拆成背景、名词定义、核心原则、业务规则、验收标准和待确认问题。
- **权限与可见性建模**：区分存在、可见、可搜索、可导出、可操作、可删除和审计保留。
- **状态流转补齐**：适合处理邀请、审批、删除、恢复、迁移、转换、重复操作等生命周期规则。
- **多来源输入处理**：支持文档、截图、PDF、表格、Figma、网页等来源的需求抽取流程。
- **评审导向输出**：帮助发现角色边界、服务端越权、搜索泄露、历史数据迁移、深链访问等风险。
- **本地知识库沉淀**：自动维护“图书馆目录式”笔记，记录稳定设计结论和跨模块关联。

## 仓库结构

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

## 安装方式

将仓库克隆到 Codex skills 目录：

```bash
git clone https://github.com/fy-github/confluence-requirements-spec-skill.git ~/.codex/skills/confluence-requirements-spec
```

或者手动复制：

```bash
mkdir -p ~/.codex/skills
cp -R confluence-requirements-spec-skill ~/.codex/skills/confluence-requirements-spec
```

安装后重启或刷新 Agent 会话，让 Skill 元数据重新加载。

## 使用示例

整理粗略需求：

```text
使用 $confluence-requirements-spec，把下面这段权限需求整理成 Confluence PRD，并补充验收标准。
```

评审需求文档：

```text
使用 $confluence-requirements-spec，评审这个需求文档，把问题和建议以批注方式标到对应文字上。
```

生成 Jira 和测试矩阵：

```text
使用 $confluence-requirements-spec，根据这份 PRD 拆 Jira，并生成需求追踪矩阵和 QA 验收标准。
```

## 本地知识库机制

设计或评审前，Skill 会尝试从本地知识库中检索相关模块，例如同一项目、同一业务中心、相邻页面、共享权限模型或历史迁移规则。

默认知识库位置：

```text
~/.codex/memories/extensions/ad_hoc/notes/
```

如果该路径不可用，则按运行环境策略退回到工作区内的：

```text
.requirements-knowledge/notes/
```

每条知识库笔记会尽量按“图书馆目录”组织：

- 来源文档和最终产物
- 项目 / 阶段 / 模块书架路径
- 核心设计结论
- 跨功能关联关系
- 未来需要复查的开放问题
- 可复用评审启发

知识库不会用于覆盖当前需求原文，只用于补充关联视角。当前文档和用户最新说明始终优先。

## 校验命令

运行脚本测试：

```bash
python3 scripts/test_validate_confluence_spec.py
python3 scripts/test_parse_figma_url.py
python3 -m py_compile scripts/*.py
```

校验生成后的 Confluence Wiki Markup 文档：

```bash
python3 scripts/validate_confluence_spec.py path/to/spec.confluence.txt
python3 scripts/validate_confluence_spec.py --require-search-matrix --require-state-table --require-traceability-matrix path/to/spec.confluence.txt
```

## 隐私与脱敏

Skill 的本地知识库机制只应沉淀可复用的设计结论，不应保存：

- 密码、Token、Cookie、密钥
- 私有账号、客户标识、生产环境地址
- 受访问控制保护的内部链接
- 长篇原始需求全文
- 一次性过程日志或工具输出

公开分享前，请再次检查本地知识库笔记和示例文件是否包含项目私有信息。

