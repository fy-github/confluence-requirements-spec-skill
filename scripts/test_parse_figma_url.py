#!/usr/bin/env python3
"""Tests for parse_figma_url.py."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path


SCRIPT = Path(__file__).with_name("parse_figma_url.py")


def load_parser():
    spec = importlib.util.spec_from_file_location("parse_figma_url", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_design_link_with_node_and_page():
    parser = load_parser()
    result = parser.parse_figma_url(
        "https://www.figma.com/design/AbCdEf12345/Product?node-id=10-22&page-id=0%3A1&m=dev"
    )
    assert result["kind"] == "design"
    assert result["file_key"] == "AbCdEf12345"
    assert result["node_id"] == "10:22"
    assert result["page_id"] == "0:1"
    assert result["mode"] == "dev"


def test_file_link_with_comment():
    parser = load_parser()
    result = parser.parse_figma_url("https://www.figma.com/file/key987/Spec?comment-id=123456")
    assert result["kind"] == "file"
    assert result["file_key"] == "key987"
    assert result["comment_id"] == "123456"


def test_non_figma_link_is_rejected():
    parser = load_parser()
    try:
        parser.parse_figma_url("https://example.com/design/key/name")
    except ValueError as exc:
        assert "figma.com" in str(exc)
    else:
        raise AssertionError("expected ValueError")


def main() -> None:
    tests = [
        test_design_link_with_node_and_page,
        test_file_link_with_comment,
        test_non_figma_link_is_rejected,
    ]
    for test in tests:
        test()
    print(f"{len(tests)} tests passed")


if __name__ == "__main__":
    main()
