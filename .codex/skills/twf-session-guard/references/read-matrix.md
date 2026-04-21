# TeamWorkFlow Session Guard Read Matrix

## 1. 文档定位

本文档提供 `twf-session-guard` 的最小必读矩阵。

用途：

- 让 skill 在进入某个阶段前先核对最小上下文。
- 避免“还没读锁定文档就开始产出”的漂移。

---

## 2. 全局固定必读

所有 TeamWorkFlow 会话都先读：

- `specs/AI_RULES.md`
- `specs/STEERING.md`
- `specs/ARCHITECTURE.md`
- `specs/PROTOTYPE_GLOBAL.md`
- `specs/DATA_CONTRACT_GLOBAL.md`

---

## 3. 阶段增量必读矩阵

| 阶段 | 角色 | 额外必读 | 目标产出 |
| --- | --- | --- | --- |
| `/analyze` | `Architect` | `specs/BUSINESS_REQUIREMENTS.md`、`AGENTS.md` | `specs/SYSTEM_ANALYSIS.md` |
| `/decompose` | `Architect` | `specs/SYSTEM_ANALYSIS.md`、`specs/BUSINESS_REQUIREMENTS.md` | `specs/ARCHITECTURE.md` |
| `/prototype global` | `Architect` | `specs/BUSINESS_REQUIREMENTS.md`、`specs/PROTOTYPE_REVIEW.md` | `specs/PROTOTYPE_GLOBAL.md` |
| `/prototype-code global` | `FE-global / Architect` | `specs/skills/ui/design-system.md`、`specs/skills/ui/prototype-pro.md` | `prototypes/shared/` |
| `/data-contract global` | `Architect` | 当前阶段所需的全局锁定文档 | `specs/DATA_CONTRACT_GLOBAL.md` |
| `/spec <mod-00x>` | `Architect` | 无额外模块输入要求 | `REQUIREMENTS.md` |
| `/prototype <mod-00x>` | `FE-mod-00x / Architect` | `REQUIREMENTS.md`、`specs/skills/ui/prototype-pro.md`、`specs/skills/ui/component-spec.md` | `PROTOTYPE.md` |
| `/prototype-code <mod-00x>` | `FE-mod-00x / Architect` | `PROTOTYPE.md` | `prototypes/<mod-00x>/` |
| `/contract <mod-00x>` | `Architect` | `REQUIREMENTS.md`、`PROTOTYPE.md`、`specs/PROTOTYPE_REVIEW.md` | `CONTRACT.md` |
| `/design <mod-00x>` | `Architect` | `CONTRACT.md`、`FRAMEWORK_ADAPTATION.md` | `DESIGN.md` |
| `/plan <mod-00x>` | `Architect` | `DESIGN.md`、`REQUIREMENTS.md` | `TASKS.md` |
| `FE /implement <mod-00x>` | `FE-mod-00x` | `PROTOTYPE.md`、`CONTRACT.md`、`DESIGN.md`、`TASKS.md` | 前端正式代码 |
| `BE /implement <mod-00x>` | `BE-mod-00x` | `REQUIREMENTS.md`、`CONTRACT.md`、`DESIGN.md`、`TASKS.md` | 后端正式代码 |
| `/test <mod-00x>` | `QA-mod-00x / Reviewer / Architect` | `REQUIREMENTS.md`、`CONTRACT.md`、`DESIGN.md`、`TASKS.md` | 测试文档与结果 |
| 交付复盘 | `Architect / Reviewer` | `STATUS_AND_GATE_CHECKLIST.md`、`TEST_RESULT_SUMMARY.md`、`PRETEST_CHECKLIST.md` | 复盘与状态收口 |

---

## 4. 使用口径

- 先读最小必要集，再进入产出。
- 允许按阶段追加引用资料，但不能减少锁定输入。
- 如果某阶段的关键文档不存在，`twf-session-guard` 应直接阻塞，而不是替用户脑补。

