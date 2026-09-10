# Process Log

> **只追加。** 新条目写在文末的空模板位。
> 不许编辑或删除已有条目——结论被推翻时，写一条新 Action 说明推翻了哪一条，旧条目原样留着。
> 日志的价值在于它记录了你曾经相信过什么。

规则：
- 每条 Action 必须填满全部字段。`Gates` 和 `Evidence` 不许留空。
- 所有数字必须来自 `exp/*.json`，用 `python3 code/audit_claims.py` 自查。
- 术语先解释再使用；不要把内部代码名直接抛给监督者。
- 结论被推翻时，在 `Revises` 字段写清推翻了哪条。

---

# Notes [阅读内容]

<!-- 监督者可在此放入临时提示。执行者只读。 -->

（空）

---

# Log [填写内容]

## DD-MM-YY

### Action 1 · <标题>

**Stage**：`EXPLORE`

**Advances**：<C1 / C2 / C3 / DEFECT / TOOLING 之一，或 NONE。
NONE 表示这条无论结果如何都不改变方法设计或论文主张，那就不该做它。>

**Motivation**：<为什么做这条。必须指向 PROJECT.md 里的某个缺陷或某个 contribution。
若答不上"这条推进了什么"，就不该做这条。>

**Solution**：<做了什么。命令、配置、参数写清，能让人照着重跑。>

**Results**：<数字 + 产物路径。每个数字后面挂 `exp/xxx.json`。>

**Evidence**（G9 执行凭证）：
```
cmd    : <实际跑的命令>
exit   : <退出码>
artifact: exp/<file>.json
time   : <时间戳>
```

**Gates**：<本条触发/通过了哪些卡点。例：G1 已算 MDD=0.041；G4 内容对照未做，故状态仍为未确立。>

**Analysis**：<这个结果意味着什么，下一条该做什么。
若结果与既有结论矛盾，明说矛盾，不许用"协议不同"打发。>

**Revises**：<推翻/修正了哪条 Action 的哪个结论。无则写"无"。>

**Status**：<一句话当前状态。>

---

## DD-MM-YY

### Action N · <标题>

**Stage**：

**Advances**：

**Motivation**：

**Solution**：

**Results**：

**Evidence**（G9）：
```
cmd    :
exit   :
artifact:
time   :
```

**Gates**：

**Analysis**：

**Revises**：

**Status**：

---

<!-- ↑ 复制上面这块空模板追加新 Action。不要删除本注释。 -->

---

# Drift Check [填写内容]

<!-- 每 10 条 Action 强制填一次（G8）。 -->

## 截至 Action N

1. 最近 10 条里直接推进缺陷/contribution 的是：
2. 无论结果如何都不改变方法设计的是（应停掉）：
3. 当前阶段是否该切换：
