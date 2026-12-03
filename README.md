# Research Loop

一个面向**简洁、创新、本质**的科研循环骨架。

核心设计：**真系统优先 + 双层自驱闭环 + 显式调用人 + 高杠杆科学手艺**。
- **平时自主运转，不空卡**：零填表、零防御性卡点，Agent 按 `THESIS.md` 的 `Frontier` 在真实系统上自主连转 `Cycle`；有空卡时用 **Arena** 并行跑 2–3 个机制迥异的竞争假设，先造可复用小 CLI（**Build the Lever**），并用 subagent **保护主上下文**。
- **反制“伪勤奋”与局部打补丁**：默认直面真实模型、真实数据与真实失败轨迹；连败两次触发 **Attack the Premise** 直接打前提；看到收益追问 **Why not double?** 找真实瓶颈；绝不保留“也许有用”的复杂度。
- **把“人”纳入 Loop 能力（Call Human + Park & Pivot + `/ketchup`）**：遇到缺卡、缺 API、需人看长数据、或重大方向拍板时，**绝不静默降级**——挂进 `DISCUSS.md` 顶部 `NEED HUMAN` 并 `Park` 主线，切去推进其他不降级的真工作；人回来一句 `/ketchup` 就能一屏看清真正变化并直接拍板。
- **每 3–5 圈 Macro Zoom-Out + `/reframe`**：拉远审视有没有真系统硬进展、方法有没有变简单，必要时借相邻领域同构概念彻底重构问题。

---

## 双层循环

```
                 ┌──────────────────────────────────────────────┐
                 │  THESIS.md（活体大脑 / 状态寄存器）           │
                 │  Cycle #N · World Model · Frontier(Now/Park) │
                 └─────────────────────┬────────────────────────┘
                                       ↓
             ┌────────── 微循环（真系统优先，自主连转）──────────┐
             │  1. 取 Frontier，预写判据（重复操作先 Build Lever）│
             │  2. 真系统高杠杆实验（分叉/空卡跑 Arena；重活给子代理）│
             │  3. 落盘 exp/ + LAB.md → 反哺 THESIS.md          │
             │  4. 五路反馈路由，刷新 Frontier：                 │
             │     · 证实清晰 → 问 Why not double? / 进 Verify  │
             │     · 反常证伪 → 追因；连败两次 Attack Premise   │
             │     · 信号模糊 → 剥离工程噪声 / 换更干净解剖      │
             │     · 变复杂   → 严格 Keep-or-Revert / Distill   │
             │     · 需要人   → 挂 NEED HUMAN + Park & Pivot    │
             └─────────────────────────┬────────────────────────┘
                                       │
                       每 3–5 圈 / 重大转折触发
                                       ↓
             ┌───────── 宏观拉升圈（Zoom-Out / Reframe）────────┐
             │  有真系统硬进展吗？方法变简单了吗？要不要 Reframe？│
             │  → 写 DISCUSS.md 与合作者碰撞（/ketchup 同步）    │
             └──────────────────────────────────────────────────┘
```

---

## 文件结构

```
.
├── CLAUDE.md          # 入口：真系统优先、双层循环、Call Human 与七条科学底线
├── THESIS.md          # 活体大脑 / 状态寄存器：Cycle #N、Frontier(Now/Next/Parked)、World Model
├── LAB.md             # 只追加逐圈笔记：想验证什么 → 怎么测 → 看到什么 → 认知更新与五路路由
├── DISCUSS.md         # 顶部 NEED HUMAN 待人队列 + 人机共创讨论与 Zoom-Out + 少数关键参考
├── exp/               # 原始实验输出与日志（所有数字的出处）
└── .claude/skills/
    ├── research/      # 双层循环引擎：真系统优先、Build the Lever、Arena、Attack the Premise、Park & Pivot
    ├── verify/        # 验证期循环：因果对照、Explain the Number、严格 Keep-or-Revert、工程避坑
    ├── distill/       # 奥卡姆做减法、同行尖锐压力测试、论文叙事与引用核验
    ├── research-release-blog/ # 中后期发布博客：直读 exp/ 生成带定制矢量图的离线 HTML，厘清 Claims/实验并前置论文骨架
    ├── reframe/       # 跨领域重构问题：借 2–3 个相邻领域概念破局，并指明类比失效边界
    ├── ketchup/       # 合作者回来一屏同步：大白话进展 + 所有待拍板项（选项/证据/风险/推荐）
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
