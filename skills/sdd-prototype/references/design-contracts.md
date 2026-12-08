# UX 合同

## DESIGN.md

用于视觉和组件 Token。优先使用三层结构：

```text
Raw        → 设计原始值，如颜色、字体、间距、圆角、阴影
Semantic   → 语义角色，如 surface、text、danger、focus、interactive
Component  → 组件用途，如 button.primary、input.error、card.elevation
```

至少说明：

- 明暗主题和颜色角色；
- 字体家族、字重、字号和行高；
- 间距、容器、断点、圆角和阴影；
- 交互、焦点、禁用、错误和动效 Token；
- Token 来源、继承关系和每次只记录的差异；
- 所有引用的 Token 是否存在，颜色对比度是否满足已选标准。

不要把单个页面的临时值升级为系统 Token，除非它会跨两个以上的表面复用。

## EXPERIENCE.md

用于可引用的用户体验和行为契约。使用稳定的二级标题，便于 Story 和 Plan 链接到 `#section`：

- Information architecture；
- Navigation and routing；
- Key flows；
- Screen and component patterns；
- State patterns；
- Microcopy and tone of voice；
- Accessibility floor；
- Responsive behavior；
- Open questions and deferred decisions。

每个关键流程要说明主角、入口、前置条件、编号步骤、成功结果、失败分支和恢复方式。页面内容与系统行为冲突时，以 `EXPERIENCE.md` 的已确认行为为准，视觉 Mockup 只作为展示。

## BRAND.md

用于可复用的品牌合同：

- 品牌个性、受众和希望产生的感受；
- Logo/图形方向和使用禁忌；
- 颜色角色、字体方向、图像和插画语言；
- 语气与文案姿态；
- 与现有品牌包或 `DESIGN.md` 的继承/差异关系。

品牌合同不替代产品 UX；功能页面仍需单独覆盖流程、状态、权限和可访问性。

## Missing-States & Behavior Pass

外部导入、截图或 HTML 原型完成后，逐个关键表面检查：

| 状态 | 要回答的问题 |
| --- | --- |
| Default | 首次看到时用户知道下一步吗？ |
| Loading | 等待期间有什么反馈，是否能取消或重试？ |
| Empty | 没有数据时是否解释原因和下一步？ |
| Validation | 错误是否靠近输入，修复后是否保留上下文？ |
| Error | 失败原因、影响、重试和支持入口是否清楚？ |
| Offline/partial | 连接或部分结果异常时，用户能否理解数据新鲜度？ |
| Permission | 无权访问时是否泄露信息，是否说明替代路径？ |
| Focus/keyboard | 键盘和读屏能完成相同任务吗？ |
| Responsive | 小屏、放大文字和长内容是否仍可用？ |
| Recovery | 中断、返回、刷新或重复提交后能否恢复？ |
