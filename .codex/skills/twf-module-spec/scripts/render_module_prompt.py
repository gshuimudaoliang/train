from __future__ import annotations

import argparse
from pathlib import Path

from _common import find_repo_root, infer_module_name, normalize_stage


PROMPTS = {
    "spec": {
        "role": "Architect",
        "reads": [
            "specs/AI_RULES.md",
            "specs/STEERING.md",
            "specs/ARCHITECTURE.md",
            "specs/PROTOTYPE_GLOBAL.md",
            "specs/DATA_CONTRACT_GLOBAL.md",
        ],
        "task": "执行 /spec {module}，产出 specs/modules/{module}/REQUIREMENTS.md。",
        "requirements": [
            "只处理当前模块，不跨模块扩写",
            "明确模块目标、范围、成功标准、宿主复用关系",
            "区分本轮冻结范围与后续候选范围",
        ],
    },
    "prototype": {
        "role": "FE-{module}",
        "reads": [
            "specs/AI_RULES.md",
            "specs/PROTOTYPE_GLOBAL.md",
            "specs/modules/{module}/REQUIREMENTS.md",
            "specs/skills/ui/prototype-pro.md",
            "specs/skills/ui/component-spec.md",
        ],
        "task": "执行 /prototype {module}，产出 specs/modules/{module}/PROTOTYPE.md。",
        "requirements": [
            "严格按 Step A -> Step B -> Step C 顺序输出",
            "逐条引用 PROTOTYPE_GLOBAL.md 的授权边界",
            "页面至少覆盖 loading / empty / error / permission_denied",
        ],
    },
    "prototype-code": {
        "role": "FE-{module}",
        "reads": [
            "specs/AI_RULES.md",
            "specs/PROTOTYPE_GLOBAL.md",
            "specs/modules/{module}/PROTOTYPE.md",
        ],
        "task": "执行 /prototype-code {module}，产出 prototypes/{module}/。",
        "requirements": [
            "只实现冻结版 PROTOTYPE.md 中的页面",
            "使用 mock 数据，不导入 src/ 正式代码",
            "产出可演示页面，供原型汇审使用",
        ],
    },
    "contract": {
        "role": "Architect",
        "reads": [
            "specs/AI_RULES.md",
            "specs/DATA_CONTRACT_GLOBAL.md",
            "specs/PROTOTYPE_GLOBAL.md",
            "specs/PROTOTYPE_REVIEW.md",
            "specs/modules/{module}/REQUIREMENTS.md",
            "specs/modules/{module}/PROTOTYPE.md",
        ],
        "task": "执行 /contract {module}，产出 specs/modules/{module}/CONTRACT.md。",
        "requirements": [
            "先检查全局原型和模块原型是否已冻结",
            "只锁定本轮冻结页面与支撑接口",
            "继续服从 DATA_CONTRACT_GLOBAL.md，不自创跨模块实体或接口",
        ],
    },
    "design": {
        "role": "Architect",
        "reads": [
            "specs/AI_RULES.md",
            "specs/DATA_CONTRACT_GLOBAL.md",
            "specs/modules/{module}/CONTRACT.md",
            "specs/modules/{module}/FRAMEWORK_ADAPTATION.md",
        ],
        "task": "执行 /design {module}，产出 specs/modules/{module}/DESIGN.md。",
        "requirements": [
            "基于已锁定 CONTRACT 输出正式实现设计",
            "明确 API / Service / Adapter / Repository / Domain 分层",
            "不得反向修改 CONTRACT",
        ],
    },
    "plan": {
        "role": "Architect",
        "reads": [
            "specs/AI_RULES.md",
            "specs/modules/{module}/CONTRACT.md",
            "specs/modules/{module}/DESIGN.md",
        ],
        "task": "执行 /plan {module}，产出 specs/modules/{module}/TASKS.md。",
        "requirements": [
            "把实现拆成可以直接开工的任务单",
            "明确先后依赖关系",
            "任务必须与当前冻结页面和锁定接口对齐",
        ],
    },
}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Render a standard TeamWorkFlow module-stage prompt.",
    )
    parser.add_argument("--stage", required=True, help="spec, prototype, prototype-code, contract, design, or plan")
    parser.add_argument("--module", required=True, help="Module id, such as mod-001")
    parser.add_argument("--module-name", help="Optional module name override")
    parser.add_argument("--root", help="Repo root override")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    stage = normalize_stage(args.stage)
    if stage not in PROMPTS:
        raise SystemExit(f"Unsupported stage: {args.stage}")

    root = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))
    module_name = args.module_name or infer_module_name(root, args.module) or "<模块名称>"
    config = PROMPTS[stage]
    role = config["role"].format(module=args.module)
    reads = "\n".join(f"- {item.format(module=args.module)}" for item in config["reads"])
    requirements = "\n".join(f"- {item}" for item in config["requirements"])

    prompt = (
        f"角色：{role}\n"
        f"模块：{args.module} {module_name}\n\n"
        f"请先读取：\n{reads}\n\n"
        f"任务：\n{config['task'].format(module=args.module)}\n\n"
        f"要求：\n{requirements}\n"
    )
    print(prompt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
