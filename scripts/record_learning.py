#!/usr/bin/env python3
"""Append a learned rule for confluence-requirements-spec."""

from __future__ import annotations

import argparse
import re
from datetime import date
from pathlib import Path
from typing import Optional


def next_rule_id(text: str, day: str) -> str:
    compact_day = day.replace("-", "")
    pattern = re.compile(rf"LR-{compact_day}-(\d+)")
    existing = [int(match.group(1)) for match in pattern.finditer(text)]
    return f"LR-{compact_day}-{max(existing, default=0) + 1:03d}"


def build_entry(
    rule_id: str,
    day: str,
    trigger: str,
    rule: str,
    reason: Optional[str],
    supersedes: Optional[str],
) -> str:
    entry = f"- {rule_id} | status: active | date: {day} | trigger: {trigger.strip()} | rule: {rule.strip()}"
    if reason:
        entry += f" | reason: {reason.strip()}"
    if supersedes:
        entry += f" | supersedes: {supersedes.strip()}"
    return entry


def insert_active_rule(text: str, entry: str) -> str:
    marker = "\n## Superseded Rules\n"
    if marker not in text:
        raise SystemExit("learned-rules.md is missing '## Superseded Rules'")
    active, rest = text.split(marker, 1)
    if entry in active:
        return text
    return active.rstrip() + "\n\n" + entry + marker + rest


def insert_superseded_note(text: str, day: str, supersedes: Optional[str], superseded_by: str) -> str:
    if not supersedes:
        return text
    note = f"- {supersedes.strip()} | status: superseded | date: {day} | superseded-by: {superseded_by}"
    if note in text:
        return text
    if "None." in text:
        return text.replace("None.", note, 1)
    return text.rstrip() + "\n" + note + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--id", dest="rule_id")
    parser.add_argument("--trigger", required=True)
    parser.add_argument("--rule", required=True)
    parser.add_argument("--reason")
    parser.add_argument("--supersedes")
    parser.add_argument("--date", default=date.today().isoformat())
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    skill_root = Path(__file__).resolve().parents[1]
    learned_rules = skill_root / "references" / "learned-rules.md"
    text = learned_rules.read_text(encoding="utf-8")
    rule_id = args.rule_id or next_rule_id(text, args.date)
    entry = build_entry(rule_id, args.date, args.trigger, args.rule, args.reason, args.supersedes)
    updated = insert_active_rule(text, entry)
    updated = insert_superseded_note(updated, args.date, args.supersedes, rule_id)

    if args.dry_run:
        print(entry)
        return
    learned_rules.write_text(updated, encoding="utf-8")
    print(f"Recorded learned rule in {learned_rules}")


if __name__ == "__main__":
    main()
