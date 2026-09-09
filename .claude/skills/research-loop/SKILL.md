---
name: research-loop
description: 迭代科研主循环。每次唤醒、每次开始一段科研工作、或不确定"现在该做什么"时调用。会读齐宪章与闸门、检查监督者新输入、判断当前阶段、给出本轮该做的动作。也用于处理 Q&A 里的监督者意见。
---

# Research Loop

本 skill 是每轮科研工作的入口。**不要跳过第一节直接干活**——
本框架已知最贵的失误是漏看监督者的方向纠正，代价是几十到上百条 Action 的白工。

---

## 1. 唤醒序列（顺序固定，全部执行）

```bash
cat CLAUDE.md PROJECT.md docs/loop.md docs/gates.md
git log --oneline -20
git diff HEAD~1 -- 'Q&A.md' PROJECT.md    # 监督者改了什么
```

然后：

1. **扫 `Q&A.md` 找未回答的 Q。** 有就先答，答完再干别的。
   Q 是**指令**不是参考。与当前计划冲突时以 Q 为准。
2. **检查监督者有没有删改历史。** 若 `git diff` 显示 Q&A 或 process.md 的既有内容
   被大段删除（例如 "2 insertions, 114 deletions"），**从版本历史恢复原文**，
   并在回答开头说明"你这次提交删掉了 X，我已恢复；如果是有意要我重答请明说"。
   不要默认删除是有意的。
3. **读 `PROJECT.md` 的 `## 当前阶段`**，按 `docs/loop.md` 的阶段定义决定动作类型。
4. **检查是否到漂移自查节点**（Action 数 % 10 == 0，或监督者提问时）→ 执行 G8。

---

## 2. 本轮该做什么：按阶段分派

| 阶段 | 本轮动作 | 出口闸 |
| --- | --- | --- |
| `EXPLORE` | 调研竞品 → 跑通 baseline → 找可判定缺陷 | G3 |
| `FREEZE` | 把缺陷陈述定稿写进 PROJECT.md，Q&A 留痕 | — |
| `BUILD` | 造 2–3 个候选方法，最小实验筛 | G5 |
| `PROVE` | 公认 benchmark 主结果 + 全部有效对照 | G6 |
| `HARDEN` | 走 `docs/reviewer.md` 自审清单 | — |
| `WRITE` | 渲染正文，不手写数字 | G7 |

**阶段不明确时默认 `EXPLORE`。** 在缺陷没确立之前造方法是本框架的头号反模式。

---

## 3. 开工前的三个前置检查

跑任何对比实验之前：

```bash
python3 code/mdd.py --n <题量> --p <基线准确率> --paired
```

- [ ] **G1**：MDD 算出来了、填进 PROJECT.md 了吗？小于 MDD 的差值一律不许解读。
      题量不够就先扩题量，**不要先跑方法**。
- [ ] **G2**：method 类工作，竞品 baseline 复现到容差内了吗？
- [ ] **实验身份**：base model 全名+版本、benchmark 全名+划分、题量，填进 PROJECT.md 了吗？
      匿名的 base model 会让全部可溯源数字一起变成不可复现。

---

## 4. 每条 Action 的纪律

```bash
python3 code/new_action.py "<标题>" --stage <阶段>
```

写日志时：

- **Motivation 必须指向 PROJECT.md 的某个缺陷或某个 contribution。** 指不出就别做这条。
- **Evidence 必须挂真凭证**：命令、退出码、产物路径、时间戳。
  禁止写"测试全过"、"训练顺带做了评测"这类无凭证自述——这两句话本框架都栽过。
- **只追加。** 结论被推翻就写新 Action 并在 `Revises` 里指明推翻了哪条，旧条目原样留着。
- **数字全部来自 `exp/*.json`**，写完跑 `python3 code/audit_claims.py`。

长任务额外要求（G9）：结果增量写盘；产物路径含臂名+种子+时间戳防覆盖；
半成品写 `status: partial` 让下游硬拦截。

---

## 5. 回答监督者（Q&A）的格式

1. **坏消息先说。** 方法失败、数据作废、之前报错了——放开头，不要埋在第三段。
2. **术语先解释再用。** 不要把内部代码名、自造名词抛给监督者。
3. **每个数字挂产物路径。**
4. **被推翻的结论主动说明**，不许用"协议不同"打发矛盾。
5. **监督者的意见要落到清单**：计划怎么改、**停掉哪些实验**（逐条列出）。
   不许沉默地部分执行。
6. 做不到的部分明说做不到和为什么，不要含糊过去。

---

## 6. 收尾

```bash
python3 code/audit_claims.py && python3 code/check_writing_rules.py
git add -A && git commit -m "Action <N>: <标题>"
```

commit 是监督者感知你工作的唯一通道。不 commit 等于没做。
