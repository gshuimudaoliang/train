from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re


REPO_MARKER = Path("specs/AI_RULES.md")


@dataclass
class PageContract:
    name: str
    route: str


def find_repo_root(start: Path) -> Path:
    current = start.resolve()
    for candidate in [current, *current.parents]:
        if (candidate / REPO_MARKER).exists():
            return candidate
    raise FileNotFoundError(f"Could not locate repo root from {start}")


def module_slug(module: str) -> str:
    return module.replace("-", "")


def view_dir(root: Path, module: str) -> Path:
    return root / "jp-ui" / "src" / "views" / "modules" / "teamworkflow" / module_slug(module)


def component_dir(root: Path, module: str) -> Path:
    return view_dir(root, module) / "components"


def api_dir(root: Path, module: str) -> Path:
    return root / "jp-ui" / "src" / "api" / "teamworkflow" / module_slug(module)


def router_file(root: Path) -> Path:
    return root / "jp-ui" / "src" / "router" / "index.js"


def contract_file(root: Path, module: str) -> Path:
    return root / "specs" / "modules" / module / "CONTRACT.md"


def tasks_file(root: Path, module: str) -> Path:
    return root / "specs" / "modules" / module / "TASKS.md"


def normalize_name(value: str) -> str:
    base = Path(value).stem
    for suffix in ("Page", "View"):
        if base.endswith(suffix):
            base = base[: -len(suffix)]
    return re.sub(r"[^a-z0-9]+", "", base.lower())


def extract_contract_pages_and_routes(path: Path) -> list[PageContract]:
    if not path.exists():
        return []
    in_section = False
    current_name: str | None = None
    pages: list[PageContract] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("### 6.1 页面清单与路由"):
            in_section = True
            continue
        if in_section and stripped.startswith("### 6.2"):
            break
        if not in_section:
            continue
        page_match = re.match(r"^####\s+\d+\.\s+`([^`]+)`", stripped)
        if page_match:
            current_name = page_match.group(1)
            continue
        route_match = re.match(r"^- 路由：`([^`]+)`", stripped)
        if current_name and route_match:
            pages.append(PageContract(name=current_name, route=route_match.group(1)))
            current_name = None
    return pages


def extract_expected_service_files(path: Path, module: str) -> list[str]:
    if not path.exists():
        return []
    slug = module_slug(module)
    pattern = re.compile(
        rf"jp-ui/src/api/teamworkflow/{re.escape(slug)}/([A-Za-z0-9]+Service\.js)"
    )
    found: list[str] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        match = pattern.search(line)
        if match:
            found.append(match.group(1))
    return sorted(set(found))


def list_root_page_files(path: Path) -> list[str]:
    if not path.exists():
        return []
    return sorted(file.name for file in path.glob("*.vue") if file.is_file())


def list_component_files(path: Path) -> list[str]:
    if not path.exists():
        return []
    return sorted(file.name for file in path.glob("*.vue") if file.is_file())


def list_service_files(path: Path) -> list[str]:
    if not path.exists():
        return []
    return sorted(file.name for file in path.glob("*Service.js") if file.is_file())


def extract_router_entries(path: Path, module: str) -> dict[str, str]:
    if not path.exists():
        return {}
    slug = module_slug(module)
    pattern = re.compile(
        rf"path:\s*'(/teamworkflow/{re.escape(module)}/[^']*)'.*?_import\('modules/teamworkflow/{re.escape(slug)}/([^')]+)'\)"
    )
    entries: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        match = pattern.search(line)
        if match:
            entries[match.group(1)] = match.group(2)
    return entries


def find_prototype_import_violations(path: Path) -> list[tuple[str, int, str]]:
    if not path.exists():
        return []
    violations: list[tuple[str, int, str]] = []
    pattern = re.compile(r"(from\s+['\"][^'\"]*prototypes[/\\]|require\([^)]*prototypes[/\\]|prototypes[/\\])")
    for file in path.rglob("*"):
        if file.suffix.lower() not in {".js", ".ts", ".vue", ".jsx", ".tsx"}:
            continue
        rel = file.relative_to(path)
        for idx, line in enumerate(file.read_text(encoding="utf-8").splitlines(), start=1):
            if pattern.search(line):
                violations.append((rel.as_posix(), idx, line.strip()))
    return violations

