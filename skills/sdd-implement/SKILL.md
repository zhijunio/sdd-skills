---
name: sdd-implement
description: 按已批准 Story 和 approved Plan 完成一个端到端用户结果。
license: MIT
metadata:
  version: "0.0.1"
---

# 实现 Story

按已批准 Story 和 Plan 实现一项有明确边界的端到端用户结果。Story 是产品行为依据，Plan 是实现顺序和代码范围依据。

阅读调用方提供的 Story 路径及其所在目录中的 Plan 文件；未提供路径时才使用 `docs/epics/E001-<epic-slug>/S001-<story-slug>.md` 作为默认示例。根据 Story 的 `source_epic` 和同目录的 `B<story-number>-<story-slug>.md` 解析实际来源，不把默认目录作为唯一入口。确认 Story 的 `state: approved`，以及 Plan 的 `state: approved` 或 `in-progress`。如果 Story 或 Plan 缺失、未批准或与当前代码冲突，返回相应上游流程，不要自行改变产品行为。

阅读来源 Epic/PRD、相关 UX 和 `sdd-architecture`，遵循其中适用决策。若实现过程中发现重大技术冲突或缺少设计决策，先通过 `sdd-architecture` 解决，再继续；不要为常规局部选择创建设计文档。

如果没有相关设计章节，但实现需要作出影响多个模块、数据库/API、状态、迁移或兼容性的重大决策，先使用 `sdd-architecture` 再继续编码。

开始 Plan 时，使用 `python3 scripts/workflow.py transition <plan-file> in-progress` 更新其 `state`。实现前必须调用 `tdd` 技能，选择行为级测试接缝并先建立失败测试；按计划任务顺序执行 TDD 的 Red-Green-Refactor 循环。不能用“直接实现后补测试”替代 `tdd`；如果当前宿主无法调用 `tdd`，停止并报告阻塞，不得继续编码。

如果实现调查发现 Story/Plan 与 PRD、Epic、UX、架构、代码事实或用户明确要求不一致，记录为 Intent Gap 或 Source Conflict，停止编码并返回对应上游；不得用实现选择掩盖冲突。

在实现过程中运行聚焦检查；改动需要时再运行更全面的项目检查。

根据 Story 的验收标准和 Plan 的验证命令检查最终改动。使用 `code-review` 执行多 Agent 审查、验证缺口检查和需求追踪；若比较基线不合适，则直接检查当前差异并如实报告限制。

随后执行已批准 Plan `Verification` 中声明的 Build/Compile、Test 和可选 Coverage 命令。只运行 Plan 明确声明的命令，不猜测或自动安装依赖；解释型项目必须明确标记无需编译。若 Test 标记为 `Not applicable`，必须执行并通过 `Direct check`，不得伪造测试命令。编译失败、测试失败、直接检查失败或已声明的覆盖率门禁失败时，保持 Plan 的 `state` 为 `in-progress`，不得标记为 `done`。

只有验收标准、代码审查和相关验证命令均通过后，才将 Plan 的 `state` 标记为 `done`，并报告 Story、计划、完成任务、审查 Agent 状态以及 Build/Compile、Test、Coverage 的逐项结果。除非用户明确要求，不要提交或推送。
