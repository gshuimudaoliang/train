# TeamWorkFlow Global Architect Stage Map

## 1. 文档定位

本文档为 `twf-global-architect` 提供全局阶段映射。

---

## 2. 阶段映射

| 阶段 | 默认角色 | 主要输入 | 主要输出 |
| --- | --- | --- | --- |
| `/analyze` | `Architect` | `BUSINESS_REQUIREMENTS.md`、`STEERING.md`、`AGENTS.md` | `SYSTEM_ANALYSIS.md` |
| `/decompose` | `Architect` | `SYSTEM_ANALYSIS.md`、`BUSINESS_REQUIREMENTS.md`、`STEERING.md` | `ARCHITECTURE.md` |
| `/prototype global` | `Architect` | `ARCHITECTURE.md`、`BUSINESS_REQUIREMENTS.md`、`PROTOTYPE_REVIEW.md` | `PROTOTYPE_GLOBAL.md` |
| `/prototype-code global` | `FE-global / Architect` | `PROTOTYPE_GLOBAL.md`、UI 规范文档 | `prototypes/shared/` |
| `/data-contract global` | `Architect` | `ARCHITECTURE.md`、`PROTOTYPE_GLOBAL.md`、必要时引用模块契约 | `DATA_CONTRACT_GLOBAL.md` |

---

## 3. 使用口径

- 一次只做一个全局阶段。
- 全局层也必须遵守先读锁定输入、再做当前产出的顺序。
- `/prototype-code global` 只生成全局原型共享层，不写生产代码。

