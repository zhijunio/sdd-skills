---
name: sdd-plan
description: 为已批准 Story 调查代码库并生成可执行的 Plan；不改变产品行为。
license: MIT
metadata:
  version: "0.0.1"
---

# 创建 Plan

为已批准 Story 生成实现计划。Plan 是实现前的技术执行契约，记录代码地图、最小方案、任务顺序、边界场景、验证命令和剩余技术决策；它不重新定义产品行为。

## 适用场景

- Story 已批准，需要调查代码库并准备实现。
- 实现前需要明确文件、模块、依赖、测试接缝或迁移步骤。
- 已有 Plan 需要根据代码现状或已批准 Story 变化更新。

产品行为缺失或冲突时返回 `sdd-story` 或 `sdd-epic`；跨模块、API、数据库、迁移或兼容性决策使用 `sdd-architecture`，不要在计划中偷偷决定。

## 流程

1. **读取输入。** 阅读已批准 Story、来源 Epic/PRD、相关 UX 与架构设计、项目指引和当前代码。
2. **调查代码库。** 找到可复用的模块、入口、测试接缝、约定和受影响文件；把证据写入 Code Map。
3. **选择最小方案。** 确定满足 Story 的最小改动。区分现状、提议和仍需技术确认的事项；需要重大技术决策时暂停并转交 `sdd-architecture`。
4. **编排任务。** 按依赖排列实现任务。每项任务必须属于该 Story，能在完成后运行对应验证；任务只保留在 Plan 中，不创建额外实现文档。
5. **列出边界与验证。** 覆盖权限、无效输入、失败、恢复、并发或迁移等适用路径，给出可运行的验证命令。
6. **检查就绪度。** 按下方“Plan 就绪标准”检查完整性。存在 Intent Gap、来源冲突或未解决的产品/架构决策时，停止并返回对应上游技能。
7. **确认计划。** 展示完整计划，取得用户批准后使用 `python3 scripts/workflow.py transition <plan-file> approved`。批准后冻结 Intent、范围和验收；只有用户重新协商才能改动冻结部分。

## Plan 就绪标准

Plan 只有同时满足以下条件才可以批准：

- **可执行**：每项任务都有代码路径、明确动作、依赖和完成后的验证方式；
- **有序**：任务按真实依赖排列，没有循环或人为制造的依赖；
- **可验证**：每个 Acceptance 都能由用户可观察结果或明确的 Build/Test/Direct check 检查证明；Test 标记为不适用时由 Direct check 证明；
- **完整**：没有占位符、TBD、未分派的关键边界或缺失的失败/恢复路径；
- **一致**：Plan 与 Story、Epic、PRD、UX、架构和当前代码事实没有未解决冲突；
- **可交接**：Build/Compile、Test 和适用的 Coverage 命令已声明，或明确说明无需编译/覆盖率不适用。

如果实现调查发现 Story/Plan 的 Intent 与 PRD、Epic、代码事实或用户明确要求不一致，记录为 **Intent Gap**，返回 `sdd-story`、`sdd-epic` 或 `sdd-prd`，不得在 Plan 或实现阶段自行选择解释。来源文档互相矛盾时记录为 **Source Conflict**，列出冲突来源、影响和应回写的上游文档。

## 输出路径与模板

默认保存为对应 Epic 目录中的 `B001-<story-slug>.md`；对应 Story 为同一目录中的 `S001-<story-slug>.md`，编号与 Story 对应。写入前使用 `python3 scripts/workflow.py next-id --root <epic-dir> --prefix B` 获取编号，写入后使用 `python3 scripts/workflow.py validate <plan-file>` 校验；任何冲突或校验失败都停止，不覆盖文件。Epic 目录内所有文件平铺。Plan 的文件名前缀、frontmatter `id` 和标题使用同一个无连字符编号（例如 `B001`）。

```markdown
---
type: plan
id: B001
story: "S001-<story-slug>.md"
state: draft
risk: low
---

# Plan：<Story 名称>

<frozen-after-approval>
## Intent

<来自已批准 Story 的用户结果和范围>

## Acceptance

- AC-001：…

## Boundaries

**Always:** …

**Never:** …
</frozen-after-approval>

## Code Map

- `path/to/file`：相关符号、现状和要复用的约定。

## Design Notes

<最小实现方案；重大技术决定引用 sdd-architecture>

## Tasks

- [ ] <任务>（依赖：无）
- [ ] <任务>（依赖：上一个任务）

## I/O and Edge Cases

| 场景 | 输入/触发 | 可观察结果 | 验证 |
| --- | --- | --- | --- |
| … | … | … | … |

## Verification

- Build: `<compile-or-build-command>` 或 `Not applicable (<reason>)`
- Test: `<test-command>` 或 `Not applicable (<reason>)`
- Direct check: `<command>`（仅当 Test 不适用时必填）
- Coverage: `<coverage-command>`（可选；只有命令或项目配置声明阈值时才作为门禁）

## Acceptance Trace

| Story 验收标准 | 源 Epic 验收 | 需求/不变量 | Build/Test/检查 |
| --- | --- | --- | --- |
| AC-001 | AC-001 | R001 / INV-001 | `<命令或测试名称>` |

## Plan Change Log

| 日期 | 变更 | 原因 |
| --- | --- | --- |
```

## 约束

- 不改变已批准 Story、Epic 或 PRD 的产品行为。
- 不在 Plan 中替代 `sdd-architecture` 做重大技术决策。
- 不写与 Story 无关的重构、未来功能或独立实现项文档。
- `state: approved` 才表示计划已批准；未批准计划不得交给 `sdd-implement`。

## 验证

- 每项任务有代码路径、依赖和验证方式。
- 计划覆盖 Story 的全部验收标准、边界和失败恢复。
- Acceptance Trace 逐项区分 Story 验收标准和源 Epic 验收标准，并覆盖每个验收标准；不适用时明确标记原因和 Direct check。
- Code Map 与当前代码一致，命令可在项目环境中执行。
- 计划没有把技术猜测写成已批准产品行为；Intent Gap 和 Source Conflict 已返回上游或明确阻塞。
