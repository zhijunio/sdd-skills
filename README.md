# sdd-skills

<p align="center">
  <img src="./assets/readme/hero.svg" width="100%" alt="sdd-skills agent skills for spec-driven delivery, showing the main workflow and design side paths">
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue.svg"></a>
  <a href="https://www.python.org/"><img alt="Python 3.9+" src="https://img.shields.io/badge/python-3.9%2B-blue.svg"></a>
  <a href="tests/"><img alt="Tests: 17 cases" src="https://img.shields.io/badge/tests-17%20cases-blue.svg"></a>
  <a href="skills/"><img alt="Agent skills: 19" src="https://img.shields.io/badge/agent%20skills-19-blue.svg"></a>
  <a href="#流程"><img alt="Main SDD workflow: 7 stages" src="https://img.shields.io/badge/main%20workflow-7%20stages-0ea5e9.svg"></a>
</p>

面向软件交付流程的 Agent skills 集合。

## 流程

```text
sdd-route → sdd-discovery → sdd-prd → sdd-epic → sdd-story → sdd-plan → sdd-implement
                                                     ↘ sdd-prototype
                                                     ↘ sdd-architecture
                                                          ↓
                                                     code-review
```

核心技能：

- `sdd-route`：判断阶段并路由请求
- `sdd-discovery`：收敛产品决策
- `sdd-prd`、`sdd-epic`、`sdd-story`：形成产品交付契约
- `sdd-plan`：调查代码并形成实现计划
- `sdd-implement`：按批准的 Story 和 Plan 实现，必须使用 `tdd`
- `sdd-prototype`、`sdd-architecture`：设计旁路
- `code-review`：可独立使用的代码评审技能

头脑风暴、研究、草稿质疑、Git 和 `tdd` 等技能可独立使用，不属于主流程状态。

## 使用

在支持 Agent skills 的宿主中，直接调用对应技能，例如 `$sdd-route` 或 `$code-review`。技能目录中的 `SKILL.md` 是行为定义，`agents/openai.yaml` 是宿主元数据。

项目脚本只使用 Python 3：

```sh
python3 scripts/check_repo.py
python3 scripts/workflow.py routes
python3 -m unittest discover -s tests -v
```

## 许可证与第三方内容

本项目自有内容使用 MIT 许可证。部分技能携带其原始许可证和归属信息，详见 [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)。

