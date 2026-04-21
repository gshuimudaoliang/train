from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path
import re


REPO_MARKER = Path("specs/AI_RULES.md")
MODULE_STAGE_ALIASES = {
    "spec": "spec",
    "/spec": "spec",
    "prototype": "prototype",
    "/prototype": "prototype",
    "prototype-code": "prototype-code",
    "/prototype-code": "prototype-code",
    "prototypecode": "prototype-code",
    "contract": "contract",
    "/contract": "contract",
    "design": "design",
    "/design": "design",
    "plan": "plan",
    "/plan": "plan",
}

DOC_OUTPUTS = {
    "spec": Path("REQUIREMENTS.md"),
    "prototype": Path("PROTOTYPE.md"),
    "contract": Path("CONTRACT.md"),
    "design": Path("DESIGN.md"),
    "plan": Path("TASKS.md"),
}

DEFAULT_ROLE_BY_STAGE = {
    "spec": "Architect",
    "prototype": "FE-<mod-00x>",
    "contract": "Architect",
    "design": "Architect",
    "plan": "Architect",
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


def normalize_stage(stage: str) -> str:
    key = stage.strip().lower().replace(" ", "-").replace("_", "-")
    return MODULE_STAGE_ALIASES.get(key, key)


def module_dir(root: Path, module: str) -> Path:
    return root / "specs" / "modules" / module


def module_doc(root: Path, module: str, name: str) -> Path:
    return module_dir(root, module) / name


def file_contains(path: Path, needle: str) -> bool:
    if not path.exists():
        return False
    return needle in path.read_text(encoding="utf-8")


def global_prototype_frozen(root: Path) -> bool:
    return file_contains(root / "specs/PROTOTYPE_GLOBAL.md", "全局系统原型骨架-已冻结")


def module_prototype_frozen(root: Path, module: str) -> bool:
    return file_contains(module_doc(root, module, "PROTOTYPE.md"), "模块系统原型骨架-已冻结")


def contract_locked(root: Path, module: str) -> bool:
    return file_contains(module_doc(root, module, "CONTRACT.md"), "模块 CONTRACT-已锁定")


def prototype_review_frozen(root: Path, module: str) -> bool:
    path = root / "specs/PROTOTYPE_REVIEW.md"
    if not path.exists():
        return False
    pattern = re.compile(rf"\|\s*`?{re.escape(module)}`?\s*\|.*\|\s*已冻结\s*\|")
    for line in path.read_text(encoding="utf-8").splitlines():
        if pattern.search(line):
            return True
    return False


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


def template_root() -> Path:
    return Path(__file__).resolve().parents[1] / "assets" / "templates"


def template_for_stage(stage: str) -> Path:
    if stage not in DOC_OUTPUTS:
        raise ValueError(f"Stage {stage} does not scaffold a Markdown document")
    return template_root() / DOC_OUTPUTS[stage].name


def target_for_stage(root: Path, module: str, stage: str) -> Path:
    if stage not in DOC_OUTPUTS:
        raise ValueError(f"Stage {stage} does not have a document output")
    return module_doc(root, module, DOC_OUTPUTS[stage].name)


def render_template(stage: str, module: str, module_name: str) -> str:
    role = DEFAULT_ROLE_BY_STAGE[stage].replace("<mod-00x>", module)
    content = template_for_stage(stage).read_text(encoding="utf-8")
    return (
        content.replace("<mod-00x>", module)
        .replace("<模块名称>", module_name)
        .replace("<YYYY-MM-DD>", date.today().isoformat())
        .replace("<ROLE>", role)
    )
