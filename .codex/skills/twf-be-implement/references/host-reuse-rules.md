# TeamWorkFlow BE Host Reuse Rules

## 1. 文档定位

本文档压缩了 `twf-be-implement` 的最小宿主复用规则。

---

## 2. 宿主复用边界

- 优先复用 `sys_*` 主数据
- TeamWorkFlow 新增业务语义落到 `tw_*`
- 不把 TeamWorkFlow 业务规则直接散落到宿主公共模块

---

## 3. 接口与安全规则

- 每个正式接口都要有鉴权和权限控制
- API 路径必须与锁定 `CONTRACT.md` 对齐
- 跨模块接口不得越过 `DATA_CONTRACT_GLOBAL.md`

---

## 4. SQL 与配置规则

- 模块级 SQL 初始化落在 `docs/sql/<module-id>/`
- 新增表、索引、菜单和权限点要有落点
- 只补当前冻结范围所需最小落地物

