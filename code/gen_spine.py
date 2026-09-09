#!/usr/bin/env python3
"""从产物渲染论文主线。正文数字不手写 —— 这是 G7 的机制保障。

    python3 code/gen_spine.py

读 paper/spine.tpl.md，把 {id.field} 占位符替换成 registry/claims.md 登记的产物值。
占位符解析不了就**渲染失败**，不静默留空 —— 让编造数字这件事过不了编译。
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_claims import parse_rows, resolve, EMPTY, LEDGER  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TPL = os.path.join(ROOT, "paper", "spine.tpl.md")
OUT = os.path.join(ROOT, "paper", "spine.md")


def main():
    for p in (TPL, LEDGER):
        if not os.path.exists(p):
            print("缺文件: {}".format(p))
            return 1

    # id -> (value, status)
    table = {}
    for r in parse_rows(LEDGER):
        if r["artifact"] in EMPTY:
            continue
        val, err = resolve(r["artifact"])
        table[r["id"]] = (None if err else val, r["status"], err)

    with open(TPL, encoding="utf-8") as f:
        tpl = f.read()

    errors, used = [], 0

    def sub(m):
        nonlocal used
        key = m.group(1)
        cid = key.split(".")[0]
        if cid not in table:
            errors.append("占位符 {{{}}} 在 claims ledger 里没有登记".format(key))
            return m.group(0)
        val, status, err = table[cid]
        if err:
            errors.append("{{{}}}: {}".format(key, err))
            return m.group(0)
        if status == "已推翻":
            errors.append("{{{}}}: 该主张状态为'已推翻'，不许写进正文".format(key))
            return m.group(0)
        if status != "可声称":
            errors.append("{{{}}}: 状态为'{}'，只有'可声称'才能进正文 (G4)".format(key, status))
            return m.group(0)
        used += 1
        return "{:.4f}".format(val) if isinstance(val, float) else str(val)

    rendered = re.sub(r"\{([\w.]+)\}", sub, tpl)

    print("=== 渲染论文主线 ===")
    for e in errors:
        print("  [FAIL] {}".format(e))
    if errors:
        print("")
        print("渲染失败：{} 处。正文不会被写出。".format(len(errors)))
        return 1

    with open(OUT, "w", encoding="utf-8") as f:
        f.write(rendered)
    print("已写出 paper/spine.md，替换 {} 个数字，全部来自产物。".format(used))
    return 0


if __name__ == "__main__":
    sys.exit(main())
