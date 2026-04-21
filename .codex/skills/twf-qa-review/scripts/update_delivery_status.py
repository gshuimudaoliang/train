from __future__ import annotations

import argparse
import sys
from pathlib import Path

from _common import DOC_ARTIFACTS, find_repo_root, infer_module_name, module_doc, render_template


DEFAULT_ROLE_BY_ARTIFACT = {
    "test-cases": "QA-<mod-00x>",
    "test-result-summary": "QA-<mod-00x>",
    "pretest-checklist": "Architect",
    "status-and-gate-checklist": "Architect",
    "delivery-process": "Architect",
}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Scaffold QA closure documents for a TeamWorkFlow module.",
    )
    parser.add_argument("--artifact", required=True, choices=sorted(DOC_ARTIFACTS.keys()))
    parser.add_argument("--module", required=True, help="Module id, such as mod-001")
    parser.add_argument("--module-name", help="Optional module name override")
    parser.add_argument("--role", help="Optional role override")
    parser.add_argument("--root", help="Repo root override")
    parser.add_argument("--force", action="store_true", help="Overwrite an existing file")
    parser.add_argument("--stdout", action="store_true", help="Print content instead of writing to disk")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    root = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))
    module_name = args.module_name or infer_module_name(root, args.module) or "<模块名称>"
    role = (args.role or DEFAULT_ROLE_BY_ARTIFACT[args.artifact]).replace("<mod-00x>", args.module)
    rendered = render_template(args.artifact, args.module, module_name, role)

    if args.stdout:
        print(rendered)
        return 0

    target = module_doc(root, args.module, DOC_ARTIFACTS[args.artifact])
    if target.exists() and not args.force:
        print(f"Refusing to overwrite existing file: {target}", file=sys.stderr)
        return 1

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(rendered, encoding="utf-8")
    print(f"Wrote {target.relative_to(root).as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
