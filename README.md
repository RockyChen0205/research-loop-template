# Research Loop —— 迭代科研模板

一个把"做科研"变成可审计循环的项目骨架。核心主张：

> **让编造过不了检查。** 在 prompt 里写"不要编造数字"没有约束力；
> 让没有产物支撑的数字在脚本里失败才有。

面向：AI/ML 方向、以顶会为目标、由人监督 + AI 执行（或多 agent 并行）的科研项目。

---

## 快速开始

```bash
cp -r research-loop-template ~/my-project && cd ~/my-project
git init && git add -A && git commit -m "init research loop"

# 1. 填宪章：North Star 要高远，Scope 必须窄到一个具体缺陷
$EDITOR PROJECT.md

# 2. 开工前先算测量门槛（这一步省不掉）
python3 code/mdd.py --n 300 --p 0.55 --paired

# 3. 每条工作生成一条 Action
python3 code/new_action.py "跑通 XXX baseline" --stage EXPLORE

# 4. 收尾自查
python3 code/audit_claims.py && python3 code/check_writing_rules.py
```

---

## 文件地图

| 文件 | 作用 |
| --- | --- |
| `CLAUDE.md` | 入口。每次唤醒必读顺序、五条硬规则 |
| `PROJECT.md` | 课题宪章。North Star / Scope / 实验身份 / 三个 contribution / kill criteria |
| `process.md` | **只追加**的动作日志。每条 Action 带执行凭证 |
| `Q&A.md` | 监督者指令通道。Q 是指令不是参考 |
| `docs/loop.md` | 方法论：六个阶段、怎么找 idea、反模式清单 |
| `docs/gates.md` | 九道卡点。不通过不许往下走 |
| `docs/reviewer.md` | 审稿人自审清单（七组质疑） |
| `lessons/LESSONS.md` | 执行者错题本。一行索引 + 细节另存，每次被纠正后追加 |
| `registry/claims.md` | 主张台账。未确立 / 可声称 / 已推翻 |
| `registry/competitors.md` | 竞品登记。**这些作者就是你的审稿人** |
| `code/*.py` | 卡点的可执行部分（stdlib only，Python 3.9+） |
| `exp/*.json` | 实验产物。所有数字的唯一来源 |
| `paper/spine.tpl.md` | 正文模板，数字用占位符，从产物渲染 |

---

## 六个阶段

```
EXPLORE → FREEZE → BUILD → PROVE → HARDEN → WRITE
   ↑                  |
   └──────────────────┘   BUILD 失败回 EXPLORE，不是硬修
```

**EXPLORE 的产物不是 idea，是缺陷。** 一眼能看出的 idea 大概率没价值——
别人也一眼看得出，早做完了。有价值的 idea 长在实验里，尤其长在**复现竞品 baseline** 的过程里。

---

## 九道卡点

| | 卡点 | 一句话 |
| --- | --- | --- |
| G1 | 测量门槛 | 先算 MDD，小于它的差值不许解读 |
| G2 | Baseline 复现 | 跑自己方法前先把竞品跑通到容差内 |
| G3 | 缺陷确立 | 可判定 + 下游要紧 + 别人没指出过 |
| G4 | 可声称 | 产物 + 超 MDD + 多种子 + 校正 + 有效对照 + 凭证 |
| G5 | 方法生死 | 最小实验不赢就换想法，不要修补 |
| G6 | 主结果 | 公认 benchmark + 竞品 + 结构性公平 + 全部对照 |
| G7 | 写作解冻 | G6 之前不写正文一个字 |
| G8 | 漂移 | 每 10 条 Action 强制自查"这推进了什么" |
| G9 | 执行凭证 | 禁止无凭证自述（"测试全过"） |

---

## 内置的 Skill

放在 `.claude/skills/`，进入项目目录即可用：

| skill | 何时调用 |
| --- | --- |
| `research-loop` | 每次唤醒、不确定该做什么、处理监督者意见 |
| `experiment-gate` | 设计实验、解读差值、判定能否声称 |
| `claim-ledger` | 得到结果、想写数字、升级/降级结论 |
| `baseline-repro` | method 类工作开工前（也是找 idea 效率最高的动作） |
| `competitor-survey` | 定 idea 前、声称新颖性前 |
| `reviewer-sim` | 主结果成立后、投稿前 |

---

## 这套东西为什么长这样

设计来自一次长周期科研项目的复盘。那个项目最终所有方法方案都被自己否证，
可写进论文的干净贡献点是零。**它的失败不是不努力**——它的统计严谨性远超平均，
有数字溯源审计、有配对检验、有多重比较校正。失败源于几个**架构性缺口**：

| 缺口 | 后果 | 本模板的对策 |
| --- | --- | --- |
| 查了数字有没有出处，没查**题量够不够撑起这个差距** | 大量精力用于解读随机波动级别的差值，全部作废 | G1，开工前强制算 MDD |
| 审计了结果，没审计**动作** | 日志写"测试全过"实际从未跑过；"顺带做了评测"实际无评测代码 | G9 执行凭证 |
| 没审计**实验身份** | 全部数字可溯源，但 base model 和 benchmark 从未记名 | PROJECT.md 实验身份表 |
| 没有防漂移机制 | 长期偏离主线，靠人在很晚才发现 | G8，每 10 条自查 |
| 先有方法再找缺陷 | sunk cost 绑住，为保住已实现模块而拒绝证据 | EXPLORE 先于 BUILD，FREEZE 定稿缺陷 |

第一条最值得强调。"每个数字都能追到产物"和"这个数字大到不可能是随机波动"
是两件独立的事，做到前者不代表做到后者。只做前者会让你在噪声里找规律，
而且找得很努力、很严谨、很有条理。

举个数：300 题的评测集上你比 baseline 高 1 个点，这 1 个点没有意义，
换一批 300 题可能就反过来。要让它站得住，题量得上几千。

那个项目**唯一没被推翻**的产出是它的测量工具：任务敏感性筛选、
有效容量对照的设计、测量门槛量化。所以本模板把这类东西提升为 C3（第三个 contribution），
而不是当副产品——**它是风险最低的投资**，方法失败了它还在。

---

## 环境

Python 3.9+，仅标准库，无外部依赖。
