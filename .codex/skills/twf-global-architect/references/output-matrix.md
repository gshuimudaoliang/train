# TeamWorkFlow Global Architect Output Matrix

## 1. 文档定位

本文档定义 `twf-global-architect` 每个阶段的最小输出范围。

---

## 2. 输出矩阵

| 阶段 | 输出路径 | 最小必须包含 |
| --- | --- | --- |
| `/analyze` | `specs/SYSTEM_ANALYSIS.md` | 当前定位、技术挑战、选型建议、架构模式、人工决策项 |
| `/decompose` | `specs/ARCHITECTURE.md` | 模块编号、职责边界、依赖图、宿主复用裁决、实施顺序 |
| `/prototype global` | `specs/PROTOTYPE_GLOBAL.md` | 页面地图、导航、壳层、共享组件、授权边界、状态模型 |
| `/prototype-code global` | `prototypes/shared/` | layout、shared components、globals.css、mock users、shared types |
| `/data-contract global` | `specs/DATA_CONTRACT_GLOBAL.md` | 全局 ERD、跨模块 API 白名单、模块编码、阶段编码、Schema 骨架 |

---

## 3. 同步检查重点

全局层最容易漂移的地方：

- `ARCHITECTURE.md` 的模块清单
- `PROTOTYPE_GLOBAL.md` 的模块路由与授权边界
- `DATA_CONTRACT_GLOBAL.md` 的模块编码与阶段编码
- `prototypes/shared/` 的共享壳层是否仍存在

脚本检查时优先对齐这些信号。

