# 好测试与坏测试

## 好测试（集成风格／行为导向）

通过真实公共接口测试调用方或用户关心的行为，不 mock 内部部件：

```typescript
// 好：验证可观察行为，内部重构不受影响
test("user can checkout with valid cart", async () => {
  const cart = createCart();
  cart.add(product);
  const result = await checkout(cart, paymentMethod);
  expect(result.status).toBe("confirmed");
});
```

特征：验证外部关心的结果 · 仅用公共 API · 经得起内部重构 · 名称写 **WHAT** 而非 **HOW** · 每条测试聚焦一个逻辑断言。

## 坏测试

### 1. 耦合实现细节
```typescript
// 坏：断言内部协作者调用
test("checkout calls paymentService.process", async () => {
  const mockPayment = jest.mock(paymentService);
  await checkout(cart, payment);
  expect(mockPayment.process).toHaveBeenCalledWith(cart.total);
});
```
危险信号：mock 内部模块 · 测私有方法 · 断言调用次数／顺序 · 行为未变重构即红 · 绕过接口用旁路验证：

```typescript
// 坏：绕过接口直查数据库
test("createUser saves to database", async () => {
  await createUser({ name: "Alice" });
  const row = await db.query("SELECT * FROM users WHERE name = ?", ["Alice"]);
  expect(row).toBeDefined();
});

// 好：通过公共接口验证
test("createUser makes user retrievable", async () => {
  const user = await createUser({ name: "Alice" });
  const retrieved = await getUser(user.id);
  expect(retrieved.name).toBe("Alice");
});
```

### 2. 同义反复测试
期望值用与被测代码相同的方式重新计算，导致测试天生通过、永远抓不到逻辑错：

```typescript
// 坏：重算实现逻辑
test("calculateTotal sums line items", () => {
  const items = [{ price: 10 }, { price: 5 }];
  const expected = items.reduce((sum, i) => sum + i.price, 0);
  expect(calculateTotal(items)).toBe(expected);
});

// 好：使用独立的已知字面量／手算真值
test("calculateTotal sums line items", () => {
  expect(calculateTotal([{ price: 10 }, { price: 5 }])).toBe(15);
});
```
