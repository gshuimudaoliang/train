# TeamWorkFlow Module Spec Stage Map

## 1. 文档定位

本文档为 `twf-module-spec` 提供阶段映射表。

---

## 2. 阶段映射

| 阶段 | 默认角色 | 输入重点 | 输出 |
| --- | --- | --- | --- |
| `/spec` | `Architect` | 全局锁定文档 | `REQUIREMENTS.md` |
| `/prototype` | `FE-mod-00x / Architect` | `REQUIREMENTS.md`、`PROTOTYPE_GLOBAL.md` | `PROTOTYPE.md` |
| `/prototype-code` | `FE-mod-00x / Architect` | 冻结版 `PROTOTYPE.md` | `prototypes/<mod-00x>/` |
| `/contract` | `Architect` | 冻结原型、全局数据契约、原型汇审记录 | `CONTRACT.md` |
| `/design` | `Architect` | `CONTRACT.md`、框架适配说明 | `DESIGN.md` |
| `/plan` | `Architect` | `DESIGN.md`、`REQUIREMENTS.md` | `TASKS.md` |

---

## 3. 使用口径

- 一次只做一个阶段。
- 当前阶段的产物必须真实落盘。
- 进入下一阶段前先跑门禁检查。

