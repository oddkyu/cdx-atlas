#!/usr/bin/env python3
"""
5-Second Local Verification Example for CDX Atlas v2.0.0 (`pip install cdx-atlas`).

Usage:
    python examples/02_verify_local_savings.py path/to/your_repo_or_file
    python examples/02_verify_local_savings.py path/to/your_repo --impact my_function
"""
from __future__ import annotations

import argparse
import json
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="Measure local CDX Atlas token savings on any repo or file.")
    parser.add_argument("target", help="Path to a folder (Repo GPS map) or source/doc/JSON file.")
    parser.add_argument("--impact", default=None, help="Optional function/class name for 1-turn @impact edit pack.")
    parser.add_argument("--query", default=None, help="Optional search query for multilingual doc/code slicing.")
    args = parser.parse_args()

    try:
        from cdx_atlas import CDXAtlasEngine
    except ImportError:
        print("Install the official package first: pip install cdx-atlas", file=sys.stderr)
        return 1

    engine = CDXAtlasEngine()
    symbol = f"@impact:{args.impact}" if args.impact else None
    result = engine.smart_read_code(args.target, symbol=symbol, query=args.query)

    print("=== CDX ATLAS METRICS ===")
    print(json.dumps(result.get("metrics", {}), indent=2, ensure_ascii=False))
    print("\n=== STATUS ===")
    print(result.get("status"))
    preview = str(result.get("content", ""))
    print(f"\n=== CONTENT PREVIEW (first 600 chars of {len(preview)}) ===")
    print(preview[:600])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
