from __future__ import annotations

import argparse
import sys
from pathlib import Path

from _common import DEFAULT_ROLE_BY_STAGE, DOC_OUTPUTS, find_repo_root, normalize_stage, render_template


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Scaffold a global-stage Markdown document from a TeamWorkFlow template.",
    )
    parser.add_argument("--stage", required=True, help="analyze, decompose, prototype-global, or data-contract-global")
    parser.add_argument("--role", help="Optional role override")
    parser.add_argument("--root", help="Repo root override")
    parser.add_argument("--force", action="store_true", help="Overwrite an existing file")
    parser.add_argument("--stdout", action="store_true", help="Print content instead of writing to disk")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    stage = normalize_stage(args.stage)
    if stage not in DOC_OUTPUTS:
        print(f"Unsupported stage for scaffolding: {args.stage}", file=sys.stderr)
        return 2

    root = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))
    role = args.role or DEFAULT_ROLE_BY_STAGE[stage]
    rendered = render_template(stage, role)

    if args.stdout:
        print(rendered)
        return 0

    target = root / DOC_OUTPUTS[stage]
    if target.exists() and not args.force:
        print(f"Refusing to overwrite existing file: {target}", file=sys.stderr)
        return 1

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(rendered, encoding="utf-8")
    print(f"Wrote {target.relative_to(root).as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

