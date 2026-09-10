#!/usr/bin/env python3
"""按 Advances 字段数一遍最近的 Action 各自推进了什么 (G8)。

    python3 code/check_drift.py            # 看最近 10 条
    python3 code/check_drift.py --window 20

代码只能数"这条声称推进了什么"，数不了"它是否真的推进了"。
所以本脚本是粗筛：它挑出明显的漂移，挑不出"字段填得漂亮但实际无关"的那种。
后者只能靠 process.md 末尾的三问自答和监督者。
"""
import argparse
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(ROOT, "process.md")

VALID = {"C1", "C2", "C3", "DEFECT", "TOOLING", "NONE"}


def parse_actions(text):
    out = []
    parts = re.split(r"^### Action (\d+)\s*·\s*(.*)$", text, flags=re.M)
    for i in range(1, len(parts) - 2, 3):
        n, title, body = parts[i], parts[i + 1].strip(), parts[i + 2]
        m = re.search(r"\*\*Advances\*\*\s*[：:]\s*(.*)", body)
        raw = (m.group(1).strip() if m else "")
        if raw.startswith("<") or not raw:
            adv = None                      # 未填（模板占位符也算未填）
        else:
            adv = raw.split("（")[0].split("(")[0].strip().upper()
        out.append({"n": int(n), "title": title, "advances": adv})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--window", type=int, default=10)
    a = ap.parse_args()

    if not os.path.exists(LOG):
        print("找不到 process.md")
        return 1
    with open(LOG, encoding="utf-8") as f:
        acts = parse_actions(f.read())

    if not acts:
        print("process.md 里还没有 Action。")
        return 0

    win = acts[-a.window:]
    unfilled = [x for x in win if x["advances"] is None]
    bad = [x for x in win if x["advances"] and x["advances"] not in VALID]
    none = [x for x in win if x["advances"] == "NONE"]
    real = [x for x in win if x["advances"] in VALID - {"NONE"}]

    print("=== 漂移自查 (G8) · 最近 {} 条（共 {} 条）===".format(len(win), len(acts)))
    for x in win:
        tag = x["advances"] if x["advances"] else "未填"
        print("  Action {:>3}  {:<8}  {}".format(x["n"], tag, x["title"][:44]))
    print("")

    buckets = {}
    for x in real:
        buckets.setdefault(x["advances"], []).append(x["n"])
    if buckets:
        print("推进分布：" + "  ".join(
            "{}×{}".format(k, len(v)) for k, v in sorted(buckets.items())))
    print("直接推进：{} 条    声称 NONE：{} 条    未填：{} 条".format(
        len(real), len(none), len(unfilled)))
    print("")

    fails = []
    if bad:
        fails.append("Advances 取值非法（只能是 {}）：{}".format(
            "/".join(sorted(VALID)), ", ".join("Action " + str(x["n"]) for x in bad)))
    if unfilled:
        fails.append("{} 条未填 Advances：{}".format(
            len(unfilled), ", ".join("Action " + str(x["n"]) for x in unfilled)))
    if none:
        fails.append("{} 条自报 NONE，本不该做：{}。停掉同类后续实验，"
                     "并在 Q&A 里说明为什么做了".format(
                         len(none), ", ".join("Action " + str(x["n"]) for x in none)))
    if not real:
        fails.append("最近 {} 条没有任何一条推进缺陷或 contribution。"
                     "这就是漂移，去 Q&A 请监督者定向，不要自己硬闯".format(len(win)))
    elif len(real) * 2 < len(win):
        fails.append("最近 {} 条里只有 {} 条在推进主线，不到一半。"
                     "在 Q&A 里报告并列出要停掉的实验".format(len(win), len(real)))

    for f in fails:
        print("  [FAIL] {}".format(f))
    if fails:
        print("")
        print("不通过：{} 项。".format(len(fails)))
        print("提醒：本脚本只查字段，查不了字段填得对不对。"
              "仍需在 process.md 末尾自答三问。")
        return 1
    print("通过。仍需在 process.md 末尾自答三问——代码数不出"
          "'字段填得漂亮但实际无关'这一类。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
