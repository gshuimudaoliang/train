# TeamWorkFlow Contract Lock Rules

## 1. 文档定位

本文档为 `twf-module-spec` 的 `/contract`、`/design`、`/plan` 提供最小锁定规则。

---

## 2. `/contract` 进入条件

进入 `/contract` 前至少满足：

1. `PROTOTYPE_GLOBAL.md` 已冻结
2. 模块 `PROTOTYPE.md` 已冻结
3. `PROTOTYPE_REVIEW.md` 中该模块为 `已冻结`

---

## 3. `CONTRACT.md` 最小范围

标准包含三层：

- Layer 1：数据库设计
- Layer 2：API 接口设计
- Layer 3：前端组件契约

只锁定本轮冻结范围，不扩写未来候选页面。

---

## 4. `/design` 进入条件

- `CONTRACT.md` 已锁定
- 如有 `FRAMEWORK_ADAPTATION.md`，优先作为宿主适配输入

---

## 5. `/plan` 进入条件

- `DESIGN.md` 已存在
- 任务拆分应直接服务冻结范围
- 任务必须携带最小验证动作

