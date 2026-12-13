# sdd-skills

一组可按需使用的 Agent 技能，覆盖需求澄清、调研、设计、评审和 Git 操作。

## 独立使用 brainstorming

将 [skills/brainstorming](skills/brainstorming/SKILL.md) 所在的完整目录复制到宿主的技能目录，保留其中的参考文件、脚本和资源。无需安装其他技能。

在支持 `$` 调用的宿主中，可以这样开始对话。

> $brainstorming 我想给博客加评论。先帮我弄清读者需要什么，再确定第一版的范围和验收标准。

动机不清时，先问一个开放问题。目标明确后，按需澄清关键决定或探索多个方向。默认在对话中总结已确认的内容、建议和未决项，不自动进入设计或开发。

## 独立使用 technical-design

复制完整的 `skills/technical-design/` 目录即可使用。可以直接提供需求，也可以使用前面讨论过的摘要。

> $technical-design 读者可以私下向作者纠正文章错误，反馈内容不公开。请结合博客现有代码，说明数据如何提交、谁可以读取、提交失败后如何恢复，并给出验收场景。

默认在对话中先给推荐方案，再按风险说明取舍和验收场景。根据[可测试性设计](skills/technical-design/references/testability.md)说明如何复现关键行为、观察结果和选择测试层级。按[设计原则](skills/technical-design/references/design-principles.md)判断何时复用、何时保持独立，以及如何权衡复杂度与可靠性。只有明确要求保存或更新文件时才写入。确认后的方案可直接交给 Superpowers 的 `writing-plans` 或其他规划工具。

该技能基于 [aileron-tech/design-doc](https://github.com/aileron-tech/design-doc/tree/c9eb963fe877b8d5cadf94fe687346a76fc79a7c) 改编。局部改动可使用[简版设计](skills/technical-design/references/template.md#局部改动示例)。涉及跨模块、权限或迁移时，按需补充[架构与契约](skills/technical-design/references/architecture.md)。只有交互或技术假设会改变选择时才考虑[原型与技术验证](skills/technical-design/references/validation.md)。交付前按[审查指引](skills/technical-design/references/review.md)检查是否遗漏关键决定和失败场景。

## 技能目录

| 技能 | 用途 |
| --- | --- |
| [brainstorming](skills/brainstorming/SKILL.md) | 澄清需求、探索创意和筛选方向 |
| [technical-design](skills/technical-design/SKILL.md) | 结合项目现状提出、完善或审查技术方案 |
| [grilling](skills/grilling/SKILL.md) | 按问题之间的依赖关系分轮访谈，给出建议和理由 |
| [forge-idea](skills/forge-idea/SKILL.md) | 检验想法中的假设和薄弱环节 |
| [party-mode](skills/party-mode/SKILL.md) | 主持多角色圆桌讨论 |
| [deep-recon](skills/deep-recon/SKILL.md) | 调研问题并提供可追溯的证据 |
| [draft-critique](skills/draft-critique/SKILL.md) | 从多个角度审读草稿和决策 |
| [frontend-design](skills/frontend-design/SKILL.md) | 设计和实现前端界面 |
| [web-design-guidelines](skills/web-design-guidelines/SKILL.md) | 依据界面设计指南检查前端代码 |
| [code-review](skills/code-review/SKILL.md) | 评审代码变更和拉取请求 |
| [git-commit](skills/git-commit/SKILL.md) | 检查暂存内容并撰写提交消息 |
| [git-ship](skills/git-ship/SKILL.md) | 管理分支、验证、提交和拉取请求 |

## 仓库检查

仓库检查与 `deep-recon` 支持 Python 3.9+。`party-mode`、`brainstorming` 和 `draft-critique` 的辅助脚本及完整测试套件需要 Python 3.11+。

```sh
python3 scripts/check_repo.py
python3 -m unittest discover -s tests -v
```

## 许可证与第三方内容

本项目自有内容使用 [MIT 许可证](LICENSE)。第三方内容的许可证和归属信息请参见对应技能目录。
