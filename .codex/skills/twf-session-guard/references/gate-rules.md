# TeamWorkFlow Session Guard Gate Rules

## 1. 文档定位

本文档定义 `twf-session-guard` 需要执行的最小阶段门禁。

它不替代 `specs/AI_RULES.md`，只负责把关键门禁压缩成可执行检查项。

---

## 2. 通用门禁

所有会话先检查：

1. 是否显式声明了单一角色。
2. 是否只聚焦一个模块或一个全局步骤。
3. 是否只执行一个阶段目标。
4. 是否已经读取全局固定必读。

---

## 3. 阶段门禁

| 阶段 | 最小门禁 |
| --- | --- |
| `/spec` | 全局文档可用 |
| `/prototype` | `REQUIREMENTS.md` 已存在 |
| `/prototype-code` | `PROTOTYPE.md` 已存在 |
| `/contract` | `PROTOTYPE_GLOBAL.md` 已冻结、模块 `PROTOTYPE.md` 已冻结、`PROTOTYPE_REVIEW.md` 中该模块为 `已冻结` |
| `/design` | `CONTRACT.md` 已锁定 |
| `/plan` | `DESIGN.md` 已存在 |
| `FE /implement` | `PROTOTYPE.md`、`CONTRACT.md`、`DESIGN.md`、`TASKS.md` 已存在 |
| `BE /implement` | `REQUIREMENTS.md`、`CONTRACT.md`、`DESIGN.md`、`TASKS.md` 已存在 |
| `/test` | 前后端实现已落盘且模块测试输入文档齐备 |
| 交付复盘 | 状态清单、测试结果、提测清单已存在或已明确缺失原因 |

---

## 4. 冻结与锁定信号

脚本检查时使用以下信号：

- 全局原型冻结信号：
  - `specs/PROTOTYPE_GLOBAL.md` 中包含 `全局系统原型骨架-已冻结`
- 模块原型冻结信号：
  - `specs/modules/<mod-00x>/PROTOTYPE.md` 中包含 `模块系统原型骨架-已冻结`
- 原型汇审冻结信号：
  - `specs/PROTOTYPE_REVIEW.md` 中对应模块行包含 `已冻结`
- CONTRACT 锁定信号：
  - `specs/modules/<mod-00x>/CONTRACT.md` 中包含 `模块 CONTRACT-已锁定`

---

## 5. 执行口径

- 任一硬门禁不满足，应直接返回失败。
- 输出里必须明确告诉下一步应该补什么，而不是只说“失败”。
- “首轮开发完成”不能当成“最终关闭”。

