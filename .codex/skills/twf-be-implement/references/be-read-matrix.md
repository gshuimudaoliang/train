# TeamWorkFlow BE Implement Read Matrix

## 1. 文档定位

本文档定义 `twf-be-implement` 在正式后端开发阶段的最小必读集。

---

## 2. 固定必读

所有后端正式实现会话都先读：

- `specs/AI_RULES.md`
- `specs/DATA_CONTRACT_GLOBAL.md`
- `specs/modules/<mod-00x>/REQUIREMENTS.md`
- `specs/modules/<mod-00x>/CONTRACT.md`
- `specs/modules/<mod-00x>/DESIGN.md`
- `specs/modules/<mod-00x>/TASKS.md`

---

## 3. 建议追加引用

按需追加：

- `specs/skills/api-standard.md`
- `specs/skills/error-handling.md`
- `specs/skills/design/architecture-patterns.md`
- `specs/skills/design/database-design.md`
- `specs/skills/coding/secure-coding.md`
- `specs/skills/coding/tdd.md`

---

## 4. 交付物落点

默认落点：

- `jp-console/jeeplus-module/teamworkflow/teamworkflow-<module-id>-auth/`
- `docs/sql/<module-id>/`

说明：

- 以 `mod-001` 为例，模块目录默认为 `teamworkflow-mod-001-auth`
- 关键检查点包括控制器接口、权限注解、SQL 落点和契约对齐

