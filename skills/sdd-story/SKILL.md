---
name: sdd-story
description: 将已批准 Epic 拆分为可独立验证的端到端 Story；不拆分技术层任务。
license: MIT
metadata:
  version: "0.0.1"
---

# 创建 Story

将已批准 Epic 拆分为一个或多个端到端用户结果。Story 是产品行为与实现交接之间的最小可验证单元，包含用户可观察行为、业务规则、验收、依赖和验证意图；不把前端、后端或数据库工作拆成独立 Story。

## 适用场景

- Epic 已获批准，需要细化 Story。
- Story 地图需要修订，但产品范围没有改变。
- 已有 Story 需要根据 Epic 的已批准变更重新拆分。

需求发现、产品范围变化和方案澄清返回 `sdd-discovery` 或 `sdd-prd`；Epic 边界变化返回 `sdd-epic`；跨模块技术决策使用 `sdd-architecture`；实现计划使用 `sdd-plan`。

## 原则

- 一个 Story 对应一个可独立演示、验收和回归的端到端用户结果。
- 按用户旅程、失败域和可验证结果拆分，不按技术层、文件或团队拆分。
- 每个 Epic 需求、不变量和 OKR 测量都必须有 Story 覆盖，除非明确标为 Epic 级验证。
- Story 可以有依赖，但依赖必须是实际阻塞关系；不为方便排序而制造依赖。
- 产品行为缺失或冲突时停止并报告，不通过访谈补齐。

## 流程

1. **读取输入。** 阅读已批准 Epic、来源 PRD、相关 UX/技术 companion 和项目指引。确认 Epic `state: approved`。
2. **检查覆盖。** 列出 Epic 需求、验收、不变量、OKR 和用户旅程，识别每项归属的 Story。
3. **提出拆分。** 以端到端用户结果起草 Story 地图，说明边界、覆盖、依赖和验证方式。展示给用户确认粒度与顺序。
4. **写入 Story。** 用户批准拆分后，使用 `python3 scripts/workflow.py next-id --root <epic-dir> --prefix S` 获取下一个编号；目标文件已存在或编号发生变化时停止，不覆盖文件。在对应 Epic 目录创建 Story；每个 Story 使用下方模板，`state` 设为 `draft`。Plan 使用同一 Epic 目录中的 `B` 编号，并与 Story 的数字后缀对应。
5. **复核。** 检查覆盖闭环和依赖关系。用户批准后使用 `python3 scripts/workflow.py transition <story-file> approved`，再交给 `sdd-plan`。

编号约定：Story 的文件名前缀、frontmatter `id`、标题和下游引用使用同一个无连字符编号（例如 `S001`）；不要混用带连接符的旧编号格式。

## Story 模板

```markdown
---
type: story
id: S001
title: "<用户结果>"
source_epic: "epic.md"
state: draft
covers: [R001]
covers_okrs: [OKR-001]
source_epic_acceptance: [AC-001]
invariants: [INV-001]
---

# S001：<用户结果>

## 用户故事

作为 <角色>，我希望 <能力>，以便 <收益>。

## 范围

### 包含

### 不包含

## 行为决策

<触发、输入、结果、权限、校验、状态变化、失败与恢复>

## 验收标准

- **AC-001：** WHEN … THEN …

## 依赖

<只列实际阻塞的 Story、Epic 或已批准架构设计；没有则写“无”>

## 验证意图

<用户可观察的验证方式；不要写测试实现方案>
```

## 约束

- 不新增 PRD 未批准的产品范围或业务规则。
- 不把实现任务、技术层或测试文件写成 Story 需求。
- 保留 Epic 和 PRD 的准确来源路径与编号。
- 用户未批准时不得写入正式 Story；暂停或取消不得保存。

## 验证

- 所有 Epic 需求、不变量、OKR 测量和源 Epic 验收标准都有 Story 覆盖或明确 Epic 级验证；Story frontmatter 的 `covers_okrs` 与 `source_epic_acceptance` 必须能逐项回指来源。
- 每个 Story 都是端到端且可独立验收的用户结果。
- 验收标准可观察，包含重要边界、失败和恢复路径。
- 依赖关系无循环，且只保留实际阻塞关系。
- Story 的 `state: approved` 必须存在，才可进入 `sdd-plan`。
