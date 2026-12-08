# 模拟依赖（Mock）

在实际可行、结果确定且安全时，优先使用真实实现。如果依赖跨越了缓慢、非确定、不可用、成本高或会产生外部副作用的边界，可以使用 Mock 或 Fake。选择应服务于当前要验证的行为。

## 适合使用 Mock 的边界

测试邮件通知时，可以替换外部邮件客户端，并检查应用要求发送的收件人或内容：

```ts
const mailer = { send: mockFunction() };
const service = createRegistrationService({ mailer });

await service.register({ email: "ada@example.com" });

expect(mailer.send).toHaveBeenCalledWith({
  to: "ada@example.com",
  subject: "Welcome",
});
```

这里的 Mock 代表外部副作用。当调用本身就是相关契约时，例如是否发送通知，可以断言调用内容。

## 可行时优先使用真实测试数据库

如果待测行为涉及数据库行为，在可行时使用项目隔离的测试数据库。Mock 仓储可以验证服务层决策，却无法证明查询、约束或映射在真实数据库中正确工作。

## 默认不模拟内部协作者

```ts
const repository = { save: mockFunction() };
const service = createProfileService({ repository });
await service.create({ name: "Ada" });
expect(repository.save).toHaveBeenCalledTimes(1);
```

这只能证明发生了内部调用。实际可行时，优先通过服务公共接口检查行为，并使用轻量的真实依赖。如果内部协作本身就是契约，或真实依赖会使测试不安全或结果不确定，内部 Mock 仍可能合适；应在测试中说明这个边界。

避免断言偶然的调用次数或顺序。只有当次数或顺序会改变外部可观察行为时才检查，例如支付请求必须恰好发送一次。
