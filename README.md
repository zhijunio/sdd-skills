# sdd-skills

<p align="center">
  <img src="./assets/readme/hero.svg" width="100%" alt="sdd-skills workflow from brainstorming and design through planning, implementation, test-driven development, and review">
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue.svg"></a>
  <a href="https://www.python.org/"><img alt="Python 3.9+; some skill tools require 3.11+" src="https://img.shields.io/badge/python-3.9%2B%20(tool%20specific)-blue.svg"></a>
  <a href="tests/"><img alt="Tests: 15 cases" src="https://img.shields.io/badge/tests-15%20cases-blue.svg"></a>
  <a href="skills/"><img alt="Agent skills: 14" src="https://img.shields.io/badge/agent%20skills-14-blue.svg"></a>
  <a href="#流程"><img alt="Main SDD workflow: design, plan, implement" src="https://img.shields.io/badge/workflow-design%20%C2%B7%20plan%20%C2%B7%20implement-0ea5e9.svg"></a>
</p>

面向软件交付流程的 Agent skills 集合。

## 流程

```text
brainstorming（按需澄清） → sdd-design → sdd-plan ┬→ sdd-implement（串行）
                                                  └→ sdd-subagent-implement（并行委派）
                                                         ↘ code-review
```

- `brainstorming`：在需求不清楚时帮助澄清意图、范围和关键决定；需求已明确时可跳过
- `sdd-design`：基于已确认需求和项目现状生成设计文档
- `sdd-plan`：将批准的设计拆成短小、可验证的实现任务，并标注依赖、串行和并行组
- `sdd-implement`：由当前代理按依赖顺序串行实现，记录进度并做独立整体评审
- `sdd-subagent-implement`：为每个任务安排独立实现者和评审者，最后做全局评审与集成验证
- `code-review`：可独立使用，也可在实现后评审改动

`sdd-tdd` 是实现阶段共用的工作方式，不是额外的流程文档阶段。研究、草稿质疑和 Git 等技能可按需独立使用。

## 测试驱动实现

行为改动使用 `sdd-tdd`，按一个行为切片反复完成以下循环：

1. **Red**：先写一条聚焦行为的测试并运行，确认它因目标行为缺失而失败；测试错误或其他原因导致的失败不算有效 Red。
2. **Green**：编写通过测试所需的最小实现，再运行测试确认通过。
3. **Refactor**：测试通过后再做小范围整理，并重新运行相关测试；没有值得整理的内容时可以跳过。

每轮只覆盖一个可观察行为，再进入下一个切片。测试应通过公共接口验证真实行为，避免把实现细节或 mock 调用当成产品结果。文档和机械式配置变更可用直接检查验证，不必强行编写测试。详见 [`sdd-tdd`](skills/sdd-tdd/SKILL.md)。

每个功能范围只维护一份设计文档和一份开发计划，不维护 PRD、Epic、Story 或 ADR。文件使用同一个三位数字前缀，例如 `docs/designs/001-task-board.md` 和 `docs/plans/001-task-board.md`。设计文档记录已确认的需求和方案；计划只记录开发步骤、文件、依赖和验证方式。

## 使用

在支持 Agent skills 的宿主中，直接调用对应技能，例如 `$brainstorming`、`$sdd-design`、`$sdd-plan`、`$sdd-implement`、`$sdd-subagent-implement` 或 `$sdd-tdd`。技能目录中的 `SKILL.md` 是行为定义，`agents/openai.yaml` 是宿主元数据。

仓库检查与 `deep-recon` 支持 Python 3.9+；`party-mode`、`brainstorming` 和 `draft-critique` 的辅助脚本需要 Python 3.11+。由于测试会启动这些辅助脚本，完整测试套件需要 Python 3.11+。项目脚本只使用 Python 3：

```sh
python3 scripts/check_repo.py
python3 -m unittest discover -s tests -v
```

## 许可证与第三方内容

本项目自有内容使用 MIT 许可证。部分技能携带其原始许可证和归属信息，详见 [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)。
