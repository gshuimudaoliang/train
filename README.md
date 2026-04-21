# Train

`Train` 是一个按 `TeamWorkFlow` 协作体系初始化的项目仓库，当前处于全局层接入和项目骨架准备阶段。

## 当前状态

- 项目状态：新项目初始化
- 协作体系：`TeamWorkFlow`
- 宿主框架：待定
- 当前目标：先完成 TeamWorkFlow 全局层接入

## 目录说明

- `specs/`：项目规格事实来源
- `docs/`：模板、背景材料、项目文档与图表
- `.codex/skills/`：当前仓库内置的协作技能与辅助脚本
- `AGENTS.md`：面向 Codex / AGENTS 工具的入口说明
- `CLAUDE.md`：兼容其他代理工具的入口说明

## 开始协作前必读

根据仓库规则，开始任何任务前至少先阅读以下文件：

- [specs/AI_RULES.md](/E:/workspace/javawork/train/specs/AI_RULES.md)
- [specs/STEERING.md](/E:/workspace/javawork/train/specs/STEERING.md)
- [specs/ARCHITECTURE.md](/E:/workspace/javawork/train/specs/ARCHITECTURE.md)
- [specs/PROTOTYPE_GLOBAL.md](/E:/workspace/javawork/train/specs/PROTOTYPE_GLOBAL.md)
- [specs/DATA_CONTRACT_GLOBAL.md](/E:/workspace/javawork/train/specs/DATA_CONTRACT_GLOBAL.md)

## 协作约束

- `specs/` 是唯一规格事实来源
- 每个会话必须显式声明：`角色 + 模块 + 目标阶段`
- 单次会话只允许一个角色、一个模块、一个阶段
- 不允许绕开规格直接在对话里定义业务规则

## Git 使用

当前仓库已完成以下初始化：

- 本地 Git 仓库已创建
- 默认分支为 `main`
- 远程 `origin` 已关联 GitHub
- SSH 推送已配置

常用命令：

```bash
git status
git pull
git add .
git commit -m "your message"
git push
```

## 后续建议

建议按以下顺序继续推进：

1. 完善全局层文档骨架
2. 进入 `/analyze`
3. 稳定全局规格后再做模块拆分
