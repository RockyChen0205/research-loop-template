#!/usr/bin/env python3
"""追加一条 Action 骨架到 process.md，自动编号并带执行凭证槽位。

    python3 code/new_action.py "跑通 AdaCodec baseline" --stage EXPLORE

只追加，从不改写已有条目。同时提示是否到了强制漂移自查的节点 (G8)。
"""
import argparse
import datetime
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(ROOT, "process.md")

TPL = """
## {date}

### Action {n} · {title}

**Stage**：`{stage}`

**Advances**：<C1 / C2 / C3 / DEFECT / TOOLING 之一，或 NONE。
写 NONE 表示这条无论结果如何都不改变方法设计或论文主张——那就不该做它。>

**Motivation**：<指向 PROJECT.md 的哪个缺陷或哪个 contribution。答不上就不该做这条。>

**Solution**：<命令、配置、参数，写到能被照着重跑。>

**Results**：<数字 + 产物路径，每个数字挂 exp/xxx.json。>

**Evidence**（G9）：
```
cmd    :
exit   :
artifact:
time   : {stamp}
```

**Gates**：<本条触发/通过了哪些卡点。>

**Analysis**：<意味着什么，下一条做什么。与既有结论矛盾就明说矛盾。>

**Revises**：无

**Status**：<一句话。>

---
"""


def next_n(text):
    ns = [int(m) for m in re.findall(r"^### Action (\d+)", text, re.M)]
    return max(ns) + 1 if ns else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("title")
    ap.add_argument("--stage", default="EXPLORE",
                    choices=["EXPLORE", "FREEZE", "BUILD", "PROVE", "HARDEN", "WRITE"])
    a = ap.parse_args()

    if not os.path.exists(LOG):
        print("找不到 process.md")
        return 1
    with open(LOG, encoding="utf-8") as f:
        text = f.read()

    n = next_n(text)
    now = datetime.datetime.now()
    block = TPL.format(date=now.strftime("%d-%m-%y"), n=n, title=a.title,
                       stage=a.stage, stamp=now.strftime("%Y-%m-%d %H:%M:%S"))

    marker = "# Drift Check [填写内容]"
    if marker in text:
        text = text.replace(marker, block.lstrip("\n") + "\n" + marker, 1)
    else:
        text += block
    with open(LOG, "w", encoding="utf-8") as f:
        f.write(text)

    print("已追加 Action {}（{}）。".format(n, a.stage))
    if n % 10 == 0:
        print("")
        print("!! Action {} 是漂移自查节点 (G8)。填 process.md 末尾的 Drift Check：".format(n))
        print("   1. 最近 10 条里哪些直接推进了缺陷/contribution？")
        print("   2. 哪些无论结果如何都不改变方法设计？（停掉，列清单）")
        print("   3. 当前阶段还对吗？")
        print("   第 1 题答不上就是漂移，去 Q&A 报告，不要自己硬闯。")
        print("   `python3 code/check_drift.py` 会按 Advances 字段先帮你数一遍。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
