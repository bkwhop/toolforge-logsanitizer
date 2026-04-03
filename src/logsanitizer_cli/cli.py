from __future__ import annotations

import argparse
import json
from pathlib import Path

from .analyzer import analyze_submission
from .config import INTAKE_FIELDS, TOOL_NAME


def _load_payload(path: Path) -> dict[str, str]:
    return json.loads(path.read_text(encoding="utf-8"))


def _template_payload() -> dict[str, str]:
    return {field["name"]: field["label"] for field in INTAKE_FIELDS}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog=TOOL_NAME)
    subcommands = parser.add_subparsers(dest="command", required=True)

    analyze_command = subcommands.add_parser("analyze")
    analyze_command.add_argument("--input", required=True, type=Path)

    subcommands.add_parser("template")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "template":
        print(json.dumps(_template_payload(), indent=2))
        return 0

    payload = _load_payload(args.input)
    report = analyze_submission(payload)
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
