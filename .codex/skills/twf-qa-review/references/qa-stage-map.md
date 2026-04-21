# TeamWorkFlow QA Review Stage Map

## 1. 文档定位

本文档为 `twf-qa-review` 提供测试与收口阶段映射。

---

## 2. 阶段映射

| 活动 | 主要目标 | 主要产物 |
| --- | --- | --- |
| `/test` | 生成并执行当前冻结范围的测试基线 | `TEST_CASES.md`、`TEST_RESULT_SUMMARY.md` |
| 提测前收口 | 判断是否具备提测或验收准备条件 | `PRETEST_CHECKLIST.md` |
| PR Review / CI 前检查 | 判断是否满足正式审查前门禁 | 缺失门禁清单、当前风险提示 |
| 交付复盘 | 统一收口当前模块状态与过程结论 | `STATUS_AND_GATE_CHECKLIST.md`、`交付过程.md` |

---

## 3. 最小判断口径

- `/test` 只覆盖冻结范围，不扩到历史需求候选项。
- 提测前收口不等于 PR Review / CI 已完成。
- 交付复盘必须区分“首轮开发完成”和“最终闭环完成”。

