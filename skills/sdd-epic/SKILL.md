---
name: sdd-epic
description: 将已批准 PRD 中的一个产品能力细化为可交接的 Epic；不进行需求发现或架构设计。
license: MIT
metadata:
  version: "0.0.1"
---

# 创建 Epic

将已批准 PRD 中的一个独立产品能力整理为 Epic 能力契约。Epic 是产品层交接物，定义用户结果、范围、行为、规则、验收和 Story 拆分边界；不规定 API、数据库、模块架构或实现步骤。

## 适用场景

- PRD 已获批准，用户希望创建或修订其中一个 Epic。
- PRD 的能力地图需要变成可供 Story 拆分的能力契约。
- 已有 Epic 需要根据已批准的 PRD 修订或评估。

需求发现、方案澄清、用户访谈、外部研究和草稿质疑使用上游技能。架构设计使用 `sdd-architecture`；Story 拆分使用 `sdd-story`。

## 原则

- 一个 Epic 代表一个完整的用户能力或业务结果，不按团队、页面、API、数据库或交付阶段划分。
- PRD 的 Epic 地图、OKR、能力、领域不变量和非目标是来源；不要静默改变它们。
- Epic 可以包含一个或多个端到端 Story；Story 不是技术层任务。
- 输入缺少或冲突的产品决策时，只报告阻塞并返回 `sdd-prd`，不要自行澄清或推荐。

## 流程

1. **读取输入。** 阅读已批准的 PRD、目标 Epic 在 PRD 中的地图项、相关原型/UX 资料、项目指引和已有 Epic。确认 PRD 的 `state: approved`。
2. **检查边界。** 确认该 Epic 有一个主要用户结果、明确的范围/非目标、相关 OKR、能力、不变量、场景和依赖。发现产品决策缺口时停止并报告上游阻塞。
3. **整理契约。** 使用下方模板写出 Epic；把已批准的产品行为写成可观察需求和验收标准。只有跨模块、API、数据库、迁移或兼容性等技术问题才转交 `sdd-architecture`。
4. **设计 Story 地图。** 按端到端用户结果提出一个或多个 Story，标明每个 Story 覆盖的需求、不变量和依赖；不要在 Epic 中写实现任务。
5. **复核并确认。** 检查范围、规则、失败恢复、验收和追踪关系，展示完整 Epic 与 Story 地图，取得用户批准后保存，并使用 `python3 scripts/workflow.py transition <epic-file> approved` 更新状态。

## 输出路径与模板

默认保存为 `docs/epics/E001-<epic-slug>/epic.md`；用户指定其他路径时遵循指定路径。保存前使用 `python3 scripts/workflow.py next-id --root <epic-root> --prefix E` 获取下一个编号，保存后使用 `python3 scripts/workflow.py validate <epic-file>` 校验；目标目录或文件已存在、编号发生变化或校验失败时停止，不覆盖文件。一个 Epic 的所有相关文件都放在该目录中，目录内平铺，不再创建 `stories/` 或其他嵌套目录。

编号约定：Epic 的文件名前缀、frontmatter `id`、标题和下游引用使用同一个无连字符编号（例如 `E001`）；Epic 内的需求从 `R001` 起按序编号。需求编号在 Epic 内唯一，跨 Epic 时通过 Epic 列或来源关系区分。

```markdown
---
type: epic
id: E001
title: "<Epic 名称>"
source_prd: "<从 Epic 文件到实际 PRD 文件的相对路径>"
state: draft
okrs: [OKR-001]
capabilities: [CAP-001]
invariants: [INV-001]
---

# E001：<Epic 名称>

## 目标结果

<用户完成什么后获得什么结果>

## 用户与场景

<引用 PRD 中的 J-* 场景>

## 范围与非目标

### 范围内

### 非目标

## 行为与业务规则

<可观察行为、权限、校验、状态变化、失败和恢复>

## 不变量

- **INV-001：** <不可违反的产品规则>

## 需求与验收

- **R001：** WHEN … THEN …
  - **AC-001：** …

## Story 地图

| Story | 用户结果 | 覆盖需求 | 覆盖 OKR | 源 Epic 验收 | 绑定不变量 | 依赖 |
| --- | --- | --- | --- | --- | --- | --- |
| S001 | … | R001 | OKR-001 | AC-001 | INV-001 | 无 |

## Done when

- …

## 交接与风险

<UX、架构设计、Story 或 Plan 所需输入；只记录已知风险>
```

## 约束

- 不访谈、不研究、不替用户决定产品范围。
- 不写架构设计、实现任务或测试实现细节。
- 保留 PRD 中无关内容；修订前重新读取并保护并发修改。
- 用户未批准时不得写入正式 Epic；暂停或取消不得保存。

## 验证

- Epic 的 `source_prd`、OKR、能力、不变量和场景可追溯。
- Epic 只有一个主要用户能力，范围与非目标清楚。
- 需求、验收、失败/恢复和权限行为可观察。
- Story 地图覆盖 Epic 需求，不按技术层拆分。
- `state: draft` 的 Epic 不得交给 Story；用户批准后将 `state` 改为 `approved`。
