# UX 模式模板与推进顺序

本文件定义当前项目 UX 模式的结构和推进顺序。默认在对话中使用；只有用户要求保存时才写入文件。

## 通用顺序

1. `context-and-goal`：目标用户、任务、范围、设备、输入来源和成功结果。
2. `existing-contracts`：PRD/Epic/Story、品牌、系统 UX、现有代码、截图和外部导入。
3. `flows-and-surfaces`：入口、页面/区域、跨页面流程、单页面关键帧。
4. `states-and-behavior`：默认、加载、空、成功、校验、失败、权限、离线、中断和恢复。
5. `visual-and-copy`：Token、层级、微文案、动效、响应式和可访问性。
6. `artifacts-and-handoff`：可视化、章节锚点、开放问题、下游引用和确认状态。

## System UX

适用于跨 Epic 的系统设计。必须覆盖：

- `DESIGN`：Raw → Semantic → Component Token、颜色模式、字体、间距、圆角、阴影、动效、组件 Token 和对比度。
- `EXPERIENCE`：全局 IA、导航、路由、断点、组件行为、全局状态、微文案语气、可访问性底线和跨 Epic 关键流程。
- 继承的品牌/组件库及只记录差异的规则。
- 系统级开放问题和需要上游产品决定的事项。

## Epic UX

适用于多页面或复杂交互 Epic。必须覆盖：

- 从系统 UX 只读继承的 Token、导航和全局状态。
- 页面/区域结构和信息层级。
- 跨页面 `Key Flows`，每步绑定 PRD/Epic 需求编号。
- 单页面复杂变换的 `K0 Default → K1 Loading → K2 Success/Error` 关键帧。
- 状态、边界、微文案、键盘/读屏、响应式和 Mockup。
- `System impact and deferred`：需要反向更新系统 UX 的内容，以及延期内容。

## Quick UX

适用于单流程工具、内部面板、局部功能或点击原型。只保留：

- 目标与 1～3 个主要表面；
- 主流程和一个关键失败分支；
- 状态和微文案表；
- 继承的视觉方向、必要的 Token 差异和线框/交互原型；
- 开放问题和进入 Story/Plan 的交接。

## Design Direction

必须记录：

| Source | Take this | Reject this | Why |
| --- | --- | --- | --- |
| 参考 URL/截图 | 要借鉴的具体结构或行为 | 要避免的具体模式 | 对目标用户和场景的影响 |

并锁定：

- Visual Density：稀疏 ↔ 密集；
- Layout Variance：对称 ↔ 编辑式不对称；
- Motion Intensity：静态 ↔ 表现性动效；
- Surface Temperature：冷静 ↔ 温暖；
- Border vs Shadow：边框优先 ↔ 阴影优先；
- 明确的 Do-Not-Do 反模式清单。

## Website Design

必须覆盖：

- 访客、入口和意识阶段：Unaware → Problem Aware → Solution Aware → Product Aware → Most Aware；
- `WHY → HOW → WHAT` 页面叙事；
- 页面、目的、入口、CTA 表；
- 价值主张、信任证明、异议处理和主/次 CTA；
- URL slug、访客意图、H1/H2、Title、Meta Description、社交预览；
- 导航、表单、定价切换、弹窗、错误和响应式规则。

## UX Audit

对每个维度给出 `Strong / Adequate / Friction / Broken`，并引用真实证据：

1. Usability and task clarity；
2. Visual hierarchy and craft；
3. State and edge coverage；
4. Accessibility and keyboard；
5. Responsive and consistency；
6. Design system and visual drift。

每个修复切片必须包含：目标表面/文件、用户可观察的修复、验证方式和优先级。审查结果不自动修改原型或代码。
