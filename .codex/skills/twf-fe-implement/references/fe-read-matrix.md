# TeamWorkFlow FE Implement Read Matrix

## 1. 文档定位

本文档定义 `twf-fe-implement` 在正式前端开发阶段的最小必读集。

---

## 2. 固定必读

所有前端正式实现会话都先读：

- `specs/AI_RULES.md`
- `specs/PROTOTYPE_GLOBAL.md`
- `specs/modules/<mod-00x>/PROTOTYPE.md`
- `specs/modules/<mod-00x>/CONTRACT.md`
- `specs/modules/<mod-00x>/DESIGN.md`
- `specs/modules/<mod-00x>/TASKS.md`

---

## 3. 建议追加引用

按需追加：

- `specs/skills/ui/design-system.md`
- `specs/skills/ui/component-spec.md`
- `specs/skills/ui/shadcn.md`
- `specs/skills/coding/tdd.md`
- `specs/skills/coding/refactoring.md`

---

## 4. 交付物落点

默认落点：

- `jp-ui/src/views/modules/teamworkflow/<module-slug>/`
- `jp-ui/src/views/modules/teamworkflow/<module-slug>/components/`
- `jp-ui/src/api/teamworkflow/<module-slug>/`
- `jp-ui/src/router/index.js`

说明：

- `<module-slug>` 默认由 `mod-001 -> mod001` 转换得到。
- 正式代码不得导入 `prototypes/`。

