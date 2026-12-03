# Research Loop

一个面向**简洁、创新、本质**的科研循环骨架。

核心设计：**真系统优先 + 双层自驱闭环 + 显式调用人（绝不静默降级）**。
- **平时自主运转，不空卡**：没有硬卡点和打卡表单，Agent 按 `THESIS.md` 的 `Frontier` 在真实系统上自主连转 `Cycle`、持续刷新认知。
- **反制“伪勤奋”与脆弱玩具**：默认直面真实模型、真实数据和真实失败轨迹；玩具/合成实验只能当隔离单一因子的解剖刀，不算真进展。
- **把“人”纳入 Loop 能力（Call Human + Park & Pivot）**：遇到缺卡、缺 API、需要人 review 长数据、或重大方向拍板时，**绝不静默降级成 trivial 问题空转**——显式挂进 `DISCUSS.md` 顶部的 `NEED HUMAN` 队列并 `Park` 主线，同时把算力切去推进其他**不降级**的真工作；人一回来处理完，立刻接回主线。
- **每 3–5 圈 Macro Zoom-Out**：拉远审视“最近有没有真系统上的硬进展、方法有没有变简单、要不要推翻重定义问题”。

---

## 双层循环

```
                 ┌──────────────────────────────────────────────┐
                 │  THESIS.md（活体大脑 / 状态寄存器）           │
                 │  Cycle #N · World Model · Frontier(Now/Park) │
                 └─────────────────────┬────────────────────────┘
                                       ↓
             ┌────────── 微循环（真系统优先，自主连转）──────────┐
             │  1. 取 Frontier 第一问，实验前写下判据            │
             │  2. 在真实系统上跑高杠杆实验 → exp/ + LAB.md      │
             │  3. 反哺 THESIS.md（更新已证实观察 / 猜想）       │
             │  4. 五路反馈路由，刷新 Frontier：                 │
             │     · 证实清晰 → 深入机理 / 切入外环 Verify       │
             │     · 反常证伪 → 追因解剖 / 重写猜想或问题        │
             │     · 信号模糊 → 剥离工程噪声 / 换更干净解剖      │
             │     · 变复杂   → 触发奥卡姆减法 (Distill)         │
             │     · 需要人   → 挂 DISCUSS.md NEED HUMAN + Park  │
             │                  并切去推进其他不降级的真工作     │
             └─────────────────────────┬────────────────────────┘
                                       │
                       每 3–5 圈 / 重大转折触发
                                       ↓
             ┌───────────── 宏观拉升圈（Zoom-Out）──────────────┐
             │  有真系统硬进展吗？方法变简单了吗？要不要重构？   │
             │  → 写 DISCUSS.md 与合作者碰撞 → 刷新 THESIS.md   │
             └──────────────────────────────────────────────────┘
```

---

## 文件结构

```
.
├── CLAUDE.md          # 入口：真系统优先、双层循环、Call Human 规则与六条底线
├── THESIS.md          # 活体大脑 / 状态寄存器：Cycle #N、Frontier(Now/Next/Parked)、World Model
├── LAB.md             # 只追加逐圈笔记：想验证什么 → 怎么测 → 看到什么 → 认知更新与五路路由
├── DISCUSS.md         # 顶部 NEED HUMAN 待人队列 + 人机共创讨论与 Zoom-Out + 少数关键参考
├── exp/               # 原始实验输出与日志（所有数字的出处）
└── .claude/skills/
    ├── research/      # 驱动真系统微循环、Call Human / Park & Pivot 与每 3–5 圈 Zoom-Out
    ├── verify/        # 验证期循环：因果对照、量级清醒、工程避坑与归因排雷
    ├── distill/       # 奥卡姆做减法、同行尖锐压力测试、论文叙事与引用核验
    └── handoff/       # 换会话交接（同步 Cycle #N、Frontier/Parked 与事实/猜想边界）
```

---

## 快速开始

```bash
cp -r research-loop-template ~/my-research && cd ~/my-research
git init && git add -A && git commit -m "init research"

# 写下本质问题、第一版直觉和 Cycle #1 在真实系统上的 Frontier
$EDITOR THESIS.md
```

之后直接和 agent 启动循环即可，无外部依赖。
