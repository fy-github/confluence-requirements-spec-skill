#!/usr/bin/env python3
"""Validate a Confluence Wiki Markup requirements specification."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List


@dataclass(frozen=True)
class Finding:
    severity: str
    message: str
    line: int = 0

    def format(self) -> str:
        location = f":{self.line}" if self.line else ""
        return f"{self.severity}{location}: {self.message}"


REQUIRED_SECTIONS = [
    "背景",
    "名词定义",
    "核心原则",
    "验收标准",
]


def has_h2_section(text: str, section_name: str) -> bool:
    pattern = re.compile(rf"^h2\.\s*(?:\d+\.\s*)?{re.escape(section_name)}\s*$", re.MULTILINE)
    return bool(pattern.search(text))


def extract_h2_section(text: str, section_name: str) -> str:
    pattern = re.compile(rf"^h2\.\s*(?:\d+\.\s*)?{re.escape(section_name)}\s*$", re.MULTILINE)
    match = pattern.search(text)
    if not match:
        return ""
    rest = text[match.end() :]
    next_h2 = re.search(r"^h2\.", rest, re.MULTILINE)
    return rest[: next_h2.start()] if next_h2 else rest


def has_confluence_table(section: str) -> bool:
    return bool(re.search(r"^\|\|.+\|\|\s*$", section, re.MULTILINE))


def has_table_header_terms(section: str, terms: Iterable[str]) -> bool:
    for line in section.splitlines():
        if line.strip().startswith("||") and all(term in line for term in terms):
            return True
    return False


def split_table_row(line: str) -> List[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def get_body_table_rows(section: str) -> List[List[str]]:
    rows: List[List[str]] = []
    for line in section.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|") or stripped.startswith("||"):
            continue
        rows.append(split_table_row(stripped))
    return rows


def traceability_rows_reference_acceptance_numbers(section: str) -> bool:
    rows = get_body_table_rows(section)
    if not rows:
        return False
    for row in rows:
        if len(row) >= 3 and re.search(r"\b\d+\b", row[2]):
            return True
    return False


def count_acceptance_rows(text: str) -> int:
    section = extract_h2_section(text, "验收标准")
    return len(re.findall(r"^\|\s*\d+\s*\|", section, re.MULTILINE))


def find_markdown_only_syntax(lines: Iterable[str]) -> List[Finding]:
    findings: List[Finding] = []
    for index, line in enumerate(lines, start=1):
        stripped = line.strip()
        if re.match(r"^#{2,6}\s+", stripped):
            findings.append(Finding("ERROR", "Markdown heading found; use Confluence h1./h2./h3. headings.", index))
        if stripped.startswith("```"):
            findings.append(Finding("ERROR", "Markdown fenced code block found inside artifact.", index))
        if re.match(r"^\|\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?$", stripped):
            findings.append(Finding("ERROR", "Markdown table separator found; use Confluence table syntax.", index))
    return findings


def find_placeholders(lines: Iterable[str]) -> List[Finding]:
    findings: List[Finding] = []
    placeholder_tokens = ("<需求标题>", "<用一小段", "<描述当前", "<关键点", "<规则", "<可测试验收点", "TODO", "[TODO]")
    for index, line in enumerate(lines, start=1):
        if any(token in line for token in placeholder_tokens):
            findings.append(Finding("ERROR", "Template placeholder or TODO remains in the artifact.", index))
    return findings


def validate_text(
    text: str,
    require_source_evidence: bool = False,
    require_search_matrix: bool = False,
    require_state_table: bool = False,
    require_traceability_matrix: bool = False,
) -> List[Finding]:
    findings: List[Finding] = []
    lines = text.splitlines()

    if not re.search(r"^h1\.\s+\S+", text, re.MULTILINE):
        findings.append(Finding("ERROR", "Missing Confluence h1. title."))
    if "{panel:title=文档目的" not in text:
        findings.append(Finding("ERROR", "Missing 文档目的 panel."))

    for section in REQUIRED_SECTIONS:
        if not has_h2_section(text, section):
            findings.append(Finding("ERROR", f"Missing required h2 section: {section}"))

    if require_source_evidence and not has_h2_section(text, "来源与依据"):
        findings.append(Finding("ERROR", "Missing required h2 section: 来源与依据"))
    if require_search_matrix and not has_h2_section(text, "搜索规则"):
        findings.append(Finding("ERROR", "Missing required h2 section: 搜索规则"))
    elif require_search_matrix and not has_confluence_table(extract_h2_section(text, "搜索规则")):
        findings.append(Finding("ERROR", "搜索规则 should contain a Confluence table."))
    if require_state_table and not has_h2_section(text, "状态变化说明"):
        findings.append(Finding("ERROR", "Missing required h2 section: 状态变化说明"))
    elif require_state_table and not has_confluence_table(extract_h2_section(text, "状态变化说明")):
        findings.append(Finding("ERROR", "状态变化说明 should contain a Confluence table."))
    if require_traceability_matrix and not has_h2_section(text, "需求追踪矩阵"):
        findings.append(Finding("ERROR", "Missing required h2 section: 需求追踪矩阵"))
    elif require_traceability_matrix:
        traceability_section = extract_h2_section(text, "需求追踪矩阵")
        if not has_table_header_terms(traceability_section, ("原始输入点", "规格条款", "验收标准", "状态")):
            findings.append(Finding("ERROR", "需求追踪矩阵 should contain columns: 原始输入点, 规格条款, 验收标准, 状态."))
        elif not traceability_rows_reference_acceptance_numbers(traceability_section):
            findings.append(Finding("ERROR", "需求追踪矩阵 rows should reference acceptance criteria numbers."))

    if "|| 名词 || 定义 ||" not in text:
        findings.append(Finding("ERROR", "Missing Confluence definition table header: || 名词 || 定义 ||"))

    acceptance_rows = count_acceptance_rows(text)
    if acceptance_rows < 3:
        findings.append(Finding("ERROR", "验收标准 should contain at least 3 numbered acceptance rows."))

    findings.extend(find_markdown_only_syntax(lines))
    findings.extend(find_placeholders(lines))
    return findings


def read_input(path: str | None) -> str:
    if path and path != "-":
        return Path(path).read_text(encoding="utf-8")
    return sys.stdin.read()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default="-", help="Spec file path, or '-' / omitted for stdin.")
    parser.add_argument("--require-source-evidence", action="store_true", help="Require h2. 来源与依据.")
    parser.add_argument("--require-search-matrix", action="store_true", help="Require h2. 搜索规则.")
    parser.add_argument("--require-state-table", action="store_true", help="Require h2. 状态变化说明.")
    parser.add_argument("--require-traceability-matrix", action="store_true", help="Require h2. 需求追踪矩阵 with acceptance references.")
    args = parser.parse_args()

    findings = validate_text(
        read_input(args.path),
        require_source_evidence=args.require_source_evidence,
        require_search_matrix=args.require_search_matrix,
        require_state_table=args.require_state_table,
        require_traceability_matrix=args.require_traceability_matrix,
    )
    if not findings:
        print("Confluence spec validation passed")
        return 0
    for finding in findings:
        print(finding.format(), file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
