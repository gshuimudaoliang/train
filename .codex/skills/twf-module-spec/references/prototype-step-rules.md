# TeamWorkFlow Prototype Step Rules

## 1. 文档定位

本文档为 `twf-module-spec` 的 `/prototype` 阶段提供三步执行规则。

---

## 2. Step A -> B -> C

### Step A：骨架冻结

必须先做：

- 引用 `PROTOTYPE_GLOBAL.md` 的授权边界
- 确认模块壳层、布局模式、页面范围
- 只输出结构和页面骨架，不填细节文案

### Step B：内容注入

必须做到：

- 每条关键内容都能回溯到来源章节
- 不自由扩写未授权页面
- 不提前固化字段级接口细节

### Step C：边界补全

必须补齐：

- `loading`
- `empty`
- `error`
- `permission_denied`

治理型页面额外建议覆盖：

- `blocked`
- `locked`
- `pending_approval`

---

## 3. 禁止事项

- 跳过 Step A 直接写页面细节
- 用模块原型推翻 `PROTOTYPE_GLOBAL.md`
- 把 `/prototype` 直接写成 `/prototype-code`

