# TeamWorkFlow FE Implementation Rules

## 1. 文档定位

本文档压缩了 `twf-fe-implement` 的最小实施规则。

---

## 2. 范围规则

- 只实现冻结页面。
- 只接入锁定 API。
- 不扩写未冻结页面。
- 不把原型 mock 逻辑直接带进正式代码。

---

## 3. 结构规则

- 页面代码落在 `views/modules/teamworkflow/<module-slug>/`
- API 调用层落在 `api/teamworkflow/<module-slug>/`
- 共享页面内组件放在 `components/`
- 路由统一收口到 `jp-ui/src/router/index.js`

---

## 4. 必查规则

- 不得 import `prototypes/`
- 路由必须与 `CONTRACT.md` 锁定路由对齐
- 页面文件数量不得明显超出冻结页面范围
- API service 文件应与 `TASKS.md` 或设计落点一致

