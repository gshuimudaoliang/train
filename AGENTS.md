# Train  Codex / AGENTS 入口

## 入口定位

本文件是 Codex 与兼容 `AGENTS.md` 的工具入口，不是项目规范的唯一事实来源。

- 协作体系：`TeamWorkFlow`
- 宿主框架：`待定`
- 业务项目：`Train`
- 统一规则主文件：`@specs/AI_RULES.md`
- 如与本文件冲突，以 `@specs/AI_RULES.md` 为准

## 开始任何任务前必须读取

- `@specs/AI_RULES.md`
- `@specs/STEERING.md`
- `@specs/ARCHITECTURE.md`
- `@specs/PROTOTYPE_GLOBAL.md`
- `@specs/DATA_CONTRACT_GLOBAL.md`

## 执行要求

- 每个会话必须显式声明角色 + 模块 + 目标阶段
- `specs/` 是唯一规格事实来源，不得绕开规格直接定义业务规则
- 单次会话只允许一个角色、一个模块、一个阶段
- 如涉及 TeamWorkFlow 阶段化执行，优先使用已安装的 `twf-session-guard`、`twf-global-architect`、`twf-module-spec`、`twf-fe-implement`、`twf-be-implement`、`twf-qa-review`
