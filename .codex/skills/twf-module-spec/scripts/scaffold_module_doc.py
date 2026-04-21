from __future__ import annotations

import argparse
import sys
from pathlib import Path

from _common import find_repo_root, infer_module_name, normalize_stage, render_template, target_for_stage


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Scaffold a module-stage Markdown document from a TeamWorkFlow skill template.",
    )
    parser.add_argument("--stage", required=True, help="spec, prototype, contract, design, or plan")
    parser.add_argument("--module", required=True, help="Module id, such as mod-001")
    parser.add_argument("--module-name", help="Optional module name override")
    parser.add_argument("--root", help="Repo root override")
    parser.add_argument("--force", action="store_true", help="Overwrite an existing file")
    parser.add_argument("--stdout", action="store_true", help="Print content instead of writing to disk")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    stage = normalize_stage(args.stage)
    if stage not in {"spec", "prototype", "contract", "design", "plan"}:
        print(f"Unsupported stage for scaffolding: {args.stage}", file=sys.stderr)
        return 2

    root = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))
    module_name = args.module_name or infer_module_name(root, args.module) or "<模块名称>"
    rendered = render_template(stage, args.module, module_name)

    if args.stdout:
        print(rendered)
        return 0

    target = target_for_stage(root, args.module, stage)
    if target.exists() and not args.force:
        print(f"Refusing to overwrite existing file: {target}", file=sys.stderr)
        return 1

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(rendered, encoding="utf-8")
    print(f"Wrote {target.relative_to(root).as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

