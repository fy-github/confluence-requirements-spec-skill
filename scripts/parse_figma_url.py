#!/usr/bin/env python3
"""Parse a Figma URL into file, node, page, and comment identifiers."""

from __future__ import annotations

import argparse
import json
from typing import Dict, Optional
from urllib.parse import parse_qs, unquote, urlparse


FIGMA_KINDS = {"design", "file", "proto", "board"}


def first(query: Dict[str, list], key: str) -> Optional[str]:
    values = query.get(key)
    return values[0] if values else None


def normalize_figma_id(value: Optional[str]) -> Optional[str]:
    if not value:
        return None
    return unquote(value).replace("-", ":")


def parse_figma_url(url: str) -> Dict[str, Optional[str]]:
    parsed = urlparse(url)
    host = parsed.netloc.lower()
    if host not in {"figma.com", "www.figma.com"} and not host.endswith(".figma.com"):
        raise ValueError("URL host must be figma.com")

    parts = [part for part in parsed.path.split("/") if part]
    if len(parts) < 2 or parts[0] not in FIGMA_KINDS:
        raise ValueError("URL must contain /design/<key>, /file/<key>, /proto/<key>, or /board/<key>")

    query = parse_qs(parsed.query)
    return {
        "kind": parts[0],
        "file_key": parts[1],
        "name": unquote(parts[2]) if len(parts) > 2 else None,
        "node_id": normalize_figma_id(first(query, "node-id")),
        "page_id": normalize_figma_id(first(query, "page-id")),
        "comment_id": first(query, "comment-id"),
        "mode": first(query, "m"),
        "raw_url": url,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    args = parser.parse_args()
    print(json.dumps(parse_figma_url(args.url), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
