from __future__ import annotations

import argparse
from pathlib import Path

from _common import (
    api_dir,
    component_dir,
    contract_file,
    extract_contract_pages_and_routes,
    extract_router_entries,
    find_prototype_import_violations,
    find_repo_root,
    list_component_files,
    list_root_page_files,
    list_service_files,
    router_file,
    view_dir,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Collect a lightweight FE validation summary for a TeamWorkFlow module.",
    )
    parser.add_argument("--module", required=True, help="Module id, such as mod-001")
    parser.add_argument("--root", help="Repo root override")
    parser.add_argument(
        "--build-status",
        default="unknown",
        choices=["pass", "fail", "unknown"],
        help="Optional external build result to include in the summary",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    root = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))
    vdir = view_dir(root, args.module)
    adir = api_dir(root, args.module)
    cdir = component_dir(root, args.module)
    rfile = router_file(root)

    contract_pages = extract_contract_pages_and_routes(contract_file(root, args.module))
    page_files = list_root_page_files(vdir)
    component_files = list_component_files(cdir)
    service_files = list_service_files(adir)
    router_entries = extract_router_entries(rfile, args.module)
    prototype_violations = find_prototype_import_violations(root / "jp-ui" / "src")

    print(f"Module: {args.module}")
    print(f"Frozen contract pages: {len(contract_pages)}")
    print(f"Page files: {len(page_files)}")
    print(f"Component files: {len(component_files)}")
    print(f"API service files: {len(service_files)}")
    print(f"Router entries: {len(router_entries)}")
    print(f"Prototype import violations: {len(prototype_violations)}")
    print(f"Build status: {args.build_status}")

    if page_files:
        print("Page files detail:")
        for name in page_files:
            print(f"- {name}")
    if service_files:
        print("API services detail:")
        for name in service_files:
            print(f"- {name}")

    failed = False
    if not page_files or not service_files or not router_entries:
        failed = True
    if prototype_violations:
        failed = True
    if args.build_status == "fail":
        failed = True

    print("Decision: FAIL" if failed else "Decision: PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

