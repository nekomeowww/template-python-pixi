from __future__ import annotations

import argparse
from collections.abc import Sequence


def greeting(name: str) -> str:
    normalized_name = name.strip()
    if not normalized_name:
        raise ValueError("name must not be empty")
    return f"Hello, {normalized_name}!"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Print a greeting.")
    parser.add_argument("name", help="Name to greet")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    print(greeting(args.name))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
