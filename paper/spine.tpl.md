# Paper Spine (Template)

> **不手写数字。** 用 `{id.field}` 占位符引用 `registry/claims.md` 登记的产物值，
> 跑 `python3 code/gen_spine.py` 渲染成 `paper/spine.md`。
>
> 占位符解析不了、或对应主张状态不是 `可声称`，**渲染会失败**——
> 这是让编造数字过不了编译的那道机制。

---

## Title

<一句话，包含缺陷和方法>

## Abstract 骨架

1. 现有做法 X 依赖假设 A。
2. 我们发现 A 在条件 Y 下不成立，代价是 Z（数字：`{C1.delta}`）。
3. 我们提出 M，机制上针对这个缺陷。
4. 在 <benchmark 全名> 上，等资源条件下 M 优于 X（`{C2.delta}`，CI `{C2.ci_low}`–`{C2.ci_high}`）。
5. 破坏对照与内容对照证明提升来自 <机制>，而非额外容量或额外训练（`{C3.control_delta}`）。

## Contribution 1 —— 缺陷发现

**主张**：

**证据**：

**为什么此前没被指出**：

## Contribution 2 —— 方法

**主张**：

**机制上为什么解决 C1 的缺陷**：

**与最接近三个工作的差别**（逐个）：

## Contribution 3 —— 验证 / 度量

**主张**：

**证据**：

## Limitations

<从 registry/claims.md 的"已推翻"表取素材。这一节写得诚实会显著提升可信度。>

## 实验设置（从 PROJECT.md 实验身份表同步）

- Base model：
- Benchmark：
- 题量 / 指标 / 瞎猜水平：
- MDD：
- 公平对齐方式（结构性保证的实现位置）：
