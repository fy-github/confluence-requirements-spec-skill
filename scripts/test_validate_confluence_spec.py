#!/usr/bin/env python3
"""Tests for validate_confluence_spec.py."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path


SCRIPT = Path(__file__).with_name("validate_confluence_spec.py")


def load_validator():
    spec = importlib.util.spec_from_file_location("validate_confluence_spec", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


VALID_SPEC = """h1. 项目权限规则优化

{panel:title=文档目的|borderStyle=solid|borderColor=#ccc|titleBGColor=#f5f5f5|bgColor=#fff}
明确项目权限、搜索和删除规则。
{panel}

h2. 1. 背景

当前权限规则需要优化。

h2. 2. 名词定义

|| 名词 || 定义 ||
| 主用户 | 租户管理员。 |

h2. 3. 核心原则

# 搜索必须遵循权限。
# 隐藏不等于删除。

h2. 4. 来源与依据

|| 来源 || 提取内容 || 置信度 || 备注 ||
| Figma frame A | 权限入口文案。 | 高 | 来自可见 UI 文案。 |

h2. 5. 验收标准

|| 编号 || 验收点 ||
| 1 | 主用户只能搜索到有权限的数据。 |
| 2 | 删除项目后权限关系被清理。 |
| 3 | 刷新页面后显示规则不变。 |
"""


VALID_COMPLEX_SPEC = VALID_SPEC.replace(
    "h2. 5. 验收标准",
    """h2. 5. 搜索规则

|| 场景 || 是否可见 || 是否可搜索到 ||
| 主用户搜索 | 按权限 | 按权限 |

h2. 6. 状态变化说明

|| 操作 || 对象属性变化 || 当前用户是否可见 || 其他影响 ||
| 删除项目 | 项目删除 | 否 | 清理权限 |

h2. 7. 需求追踪矩阵

|| 原始输入点 || 规格条款 || 验收标准 || 状态 ||
| 用户要求搜索遵循权限 | 搜索规则 | 1 | 已覆盖 |

h2. 8. 验收标准""",
)


def test_valid_spec_passes_with_source_evidence_required():
    validator = load_validator()
    findings = validator.validate_text(VALID_SPEC, require_source_evidence=True)
    assert findings == []


def test_missing_source_evidence_is_reported_when_required():
    validator = load_validator()
    text = VALID_SPEC.replace("h2. 4. 来源与依据", "h2. 4. 业务规则")
    findings = validator.validate_text(text, require_source_evidence=True)
    assert any("来源与依据" in finding.message for finding in findings)


def test_markdown_syntax_is_reported():
    validator = load_validator()
    text = VALID_SPEC + "\n## Markdown Heading\n| --- | --- |\n"
    findings = validator.validate_text(text)
    messages = "\n".join(finding.message for finding in findings)
    assert "Markdown heading" in messages
    assert "Markdown table separator" in messages


def test_missing_search_matrix_is_reported_when_required():
    validator = load_validator()
    findings = validator.validate_text(VALID_SPEC, require_search_matrix=True)
    assert any("搜索规则" in finding.message for finding in findings)


def test_missing_state_table_is_reported_when_required():
    validator = load_validator()
    findings = validator.validate_text(VALID_SPEC, require_state_table=True)
    assert any("状态变化" in finding.message for finding in findings)


def test_search_matrix_requires_confluence_table():
    validator = load_validator()
    text = VALID_SPEC.replace(
        "h2. 5. 验收标准",
        "h2. 5. 搜索规则\n\n搜索必须遵循权限。\n\nh2. 6. 验收标准",
    )
    findings = validator.validate_text(text, require_search_matrix=True)
    assert any("搜索规则 should contain a Confluence table" in finding.message for finding in findings)


def test_state_table_requires_confluence_table():
    validator = load_validator()
    text = VALID_SPEC.replace(
        "h2. 5. 验收标准",
        "h2. 5. 状态变化说明\n\n删除后隐藏。\n\nh2. 6. 验收标准",
    )
    findings = validator.validate_text(text, require_state_table=True)
    assert any("状态变化说明 should contain a Confluence table" in finding.message for finding in findings)


def test_missing_traceability_matrix_is_reported_when_required():
    validator = load_validator()
    findings = validator.validate_text(VALID_SPEC, require_traceability_matrix=True)
    assert any("需求追踪矩阵" in finding.message for finding in findings)


def test_traceability_matrix_requires_acceptance_reference():
    validator = load_validator()
    text = VALID_COMPLEX_SPEC.replace("| 用户要求搜索遵循权限 | 搜索规则 | 1 | 已覆盖 |", "| 用户要求搜索遵循权限 | 搜索规则 | AC | 已覆盖 |")
    findings = validator.validate_text(text, require_traceability_matrix=True)
    assert any("需求追踪矩阵 rows should reference acceptance criteria numbers" in finding.message for finding in findings)


def test_complex_spec_passes_with_required_matrices():
    validator = load_validator()
    findings = validator.validate_text(
        VALID_COMPLEX_SPEC,
        require_source_evidence=True,
        require_search_matrix=True,
        require_state_table=True,
        require_traceability_matrix=True,
    )
    assert findings == []


def main() -> None:
    tests = [
        test_valid_spec_passes_with_source_evidence_required,
        test_missing_source_evidence_is_reported_when_required,
        test_markdown_syntax_is_reported,
        test_missing_search_matrix_is_reported_when_required,
        test_missing_state_table_is_reported_when_required,
        test_search_matrix_requires_confluence_table,
        test_state_table_requires_confluence_table,
        test_missing_traceability_matrix_is_reported_when_required,
        test_traceability_matrix_requires_acceptance_reference,
        test_complex_spec_passes_with_required_matrices,
    ]
    for test in tests:
        test()
    print(f"{len(tests)} tests passed")


if __name__ == "__main__":
    main()
