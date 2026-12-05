#!/usr/bin/env python3
from __future__ import annotations

import argparse


def generate_about_line(product: str, audience: str, value: str) -> str:
    line = f"{product} for {audience}: {value}."
    return " ".join(line.split())


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate a concise GitHub About description line."
    )
    parser.add_argument("--product", required=True, help="Project/tool name")
    parser.add_argument("--audience", required=True, help="Target workflow or audience")
    parser.add_argument("--value", required=True, help="Main concrete value")
    args = parser.parse_args()

    result = generate_about_line(args.product, args.audience, args.value)
    print(result)
    print(f"length={len(result)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
