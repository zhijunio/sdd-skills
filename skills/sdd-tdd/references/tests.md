# 好测试与弱测试

示例使用类似 TypeScript 的伪代码；实际编写时遵循项目采用的测试框架。

## 测试可观察行为

```ts
test("customer can retrieve a created profile", async () => {
  const created = await profiles.create({ name: "Ada" });

  const result = await profiles.get(created.id);

  expect(result).toEqual({ id: created.id, name: "Ada" });
});
```

示例通过 profile 接口检查调用方依赖的结果。即使存储方式或内部服务结构改变，测试仍然有效。

## 避免测试实现细节

```ts
test("create calls the repository save method once", async () => {
  await profileService.create({ name: "Ada" });

  expect(repository.save).toHaveBeenCalledTimes(1);
});
```

即使创建 profile 的行为已经损坏，这个测试仍可能通过；无害的重构也可能让它失败。应检查调用方能否取回 profile，或接口是否返回约定结果。

## 使用独立的预期结果

```ts
test("calculates the total for two priced items", () => {
  expect(calculateTotal([{ price: 10 }, { price: 5 }])).toBe(15);
});
```

不要用和生产代码相同的计算过程推导预期值：

```ts
const expected = items.reduce((sum, item) => sum + item.price, 0);
expect(calculateTotal(items)).toBe(expected);
```

第二种写法可能让断言两侧重复同一个错误。应使用固定值、经过核算的示例或已确认的需求作为独立依据。

## 每个用例聚焦一种行为

对结果明显不同的行为分别编写用例，例如有效的 profile 和因名称为空而被拒绝的 profile。每个用例聚焦一种行为；若多个断言共同描述同一种行为，可以保留在同一用例中。

不要在实现前预先写完所有设想中的测试。采用“一条测试 → 一次最小实现”的循环，让下一条测试吸收上一轮的发现。
