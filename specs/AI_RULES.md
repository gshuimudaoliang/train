# AI_RULES

## 核心原则

- `specs/` 是唯一规格事实来源
- 任何会话都必须先声明：`角色 + 模块 + 目标阶段`
- 单次会话只允许一个角色、一个模块、一个阶段
- 不允许绕开规格直接在对话里定义业务规则
- 不允许把相邻阶段合并成一次输出

## 角色定义

- `Architect`：负责全局分析、架构拆解、全局原型、全局数据契约，以及模块规格阶段
- `FE-mod-00x`：负责模块前端正式实现
- `BE-mod-00x`：负责模块后端正式实现
- `QA-mod-00x`：负责测试、联调、验收准备和交付收口
- `Reviewer`：负责最终审查与复盘

## 全局必读文档

任何阶段开始前，至少读取：

- `specs/AI_RULES.md`
- `specs/STEERING.md`
- `specs/ARCHITECTURE.md`
- `specs/PROTOTYPE_GLOBAL.md`
- `specs/DATA_CONTRACT_GLOBAL.md`

## 阶段门禁

- `/contract` 之前必须先冻结 `PROTOTYPE.md`
- `/design` 之前必须先锁定 `CONTRACT.md`
- `/plan` 之前必须先稳定 `DESIGN.md`
- `/implement` 之前必须先具备 `TASKS.md`
- 不得把首轮开发完成当成最终关闭

## 默认阶段顺序

- 全局阶段：`/analyze -> /decompose -> /prototype global -> /data-contract global`
- 模块阶段：`/spec -> /prototype -> /contract -> /design -> /plan -> /implement -> /test`

## 模块规则

- 每个模块都应独立维护一份 `REQUIREMENTS.md`
- 默认由 `Architect` 主笔模块 `REQUIREMENTS.md`
- 模块编号统一使用 `mod-001`、`mod-002` 这类格式
