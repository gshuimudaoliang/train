from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path
import re


REPO_MARKER = Path("specs/AI_RULES.md")
DOC_ARTIFACTS = {
    "test-cases": "TEST_CASES.md",
    "test-result-summary": "TEST_RESULT_SUMMARY.md",
    "pretest-checklist": "PRETEST_CHECKLIST.md",
    "status-and-gate-checklist": "STATUS_AND_GATE_CHECKLIST.md",
    "delivery-process": "交付过程.md",
}


@dataclass
class CheckResult:
    name: str
    ok: bool
    detail: str


def find_repo_root(start: Path) -> Path:
    current = start.resolve()
    for candidate in [current, *current.parents]:
        if (candidate / REPO_MARKER).exists():
            return candidate
    raise FileNotFoundError(f"Could not locate repo root from {start}")


def module_dir(root: Path, module: str) -> Path:
    return root / "specs" / "modules" / module


def module_doc(root: Path, module: str, name: str) -> Path:
    return module_dir(root, module) / name


def module_slug(module: str) -> str:
    return module.replace("-", "")


def file_contains(path: Path, needle: str) -> bool:
    if not path.exists():
        return False
    return needle in path.read_text(encoding="utf-8")


def infer_module_name(root: Path, module: str) -> str | None:
    architecture = root / "specs/ARCHITECTURE.md"
    if not architecture.exists():
        return None
    pattern = re.compile(rf"^\|\s*`?{re.escape(module)}`?\s*\|\s*([^|]+?)\s*\|")
    for line in architecture.read_text(encoding="utf-8").splitlines():
        match = pattern.search(line)
        if match:
            return match.group(1).strip().strip("`")
    return None


def extract_section_items(path: Path, heading: str) -> list[str]:
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8").splitlines()
    capture = False
    items: list[str] = []
    target = heading.strip()
    for line in lines:
        stripped = line.strip()
        if stripped == target:
            capture = True
            continue
        if capture and stripped.startswith("## "):
            break
        if not capture:
            continue
        if stripped.startswith("- "):
            items.append(stripped[2:].strip())
        else:
            ordered_match = re.match(r"^\d+\.\s+(.*)$", stripped)
            if ordered_match:
                items.append(ordered_match.group(1).strip())
    return items


def detect_build_signals(path: Path) -> dict[str, bool]:
    return {
        "backend-build-pass": file_contains(path, "后端构建通过"),
        "frontend-build-pass": file_contains(path, "前端构建通过"),
        "ready-for-acceptance": file_contains(path, "具备继续验收与提测准备条件")
        or file_contains(path, "可进入下一步联调/验收"),
    }


def template_root() -> Path:
    return Path(__file__).resolve().parents[1] / "assets" / "templates"


def template_for_artifact(artifact: str) -> Path:
    return template_root() / DOC_ARTIFACTS[artifact]


def render_template(artifact: str, module: str, module_name: str, role: str) -> str:
    content = template_for_artifact(artifact).read_text(encoding="utf-8")
    return (
        content.replace("<mod-00x>", module)
        .replace("<模块名称>", module_name)
        .replace("<YYYY-MM-DD>", date.today().isoformat())
        .replace("<ROLE>", role)
    )

