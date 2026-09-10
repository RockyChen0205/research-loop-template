#!/usr/bin/env python3
"""数字溯源审计。registry/claims.md 里每个数字都必须能在产物里找到。

这个脚本的作用是**让编造过不了检查**。在 prompt 里写"不要编造数字"没有约束力。
凭印象写的数字会在这里失败，而不是在审稿人那里失败。

    python3 code/audit_claims.py

artifact 列格式：exp/<file>.json#<key>.<subkey>[.<index>]
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEDGER = os.path.join(ROOT, "registry", "claims.md")
TOL = 5e-4          # 数字与产物的容差
EMPTY = {"", "—", "-", "–", "N/A", "TBD", "待填"}


def parse_rows(path):
    """抓 markdown 表格里 8 列的行。"""
    rows = []
    with open(path, encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            line = line.strip()
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) < 8:
                continue
            if cells[0] in ("id", "") or set(cells[0]) <= set("-: "):
                continue
            rows.append({
                "lineno": lineno, "id": cells[0], "text": cells[1],
                "number": cells[2], "artifact": cells[3], "mdd": cells[4],
                "control": cells[5], "correction": cells[6], "status": cells[7],
            })
    return rows


def resolve(spec):
    """exp/f.json#a.b.0 -> 取值。返回 (value, error)。"""
    if "#" not in spec:
        return None, "artifact 缺少 #key 部分"
    rel, keypath = spec.split("#", 1)
    full = os.path.join(ROOT, rel)
    if not os.path.exists(full):
        return None, "产物不存在: {}".format(rel)
    try:
        with open(full, encoding="utf-8") as f:
            cur = json.load(f)
    except Exception as e:                       # noqa: BLE001
        return None, "产物无法解析: {}".format(e)

    if isinstance(cur, dict) and cur.get("status") == "partial":
        return None, "产物标记为 partial（半成品），拒绝读取 (G9)"

    for part in keypath.split("."):
        if isinstance(cur, list):
            try:
                cur = cur[int(part)]
            except (ValueError, IndexError):
                return None, "索引取不到: {}".format(part)
        elif isinstance(cur, dict):
            if part not in cur:
                return None, "键不存在: {}".format(part)
            cur = cur[part]
        else:
            return None, "无法继续下钻于 {}".format(part)
    return cur, None


def main():
    if not os.path.exists(LEDGER):
        print("找不到 {}".format(LEDGER))
        return 1

    rows = parse_rows(LEDGER)
    errors, warns, ok = [], [], 0

    for r in rows:
        rid, status = r["id"], r["status"]
        placeholder = r["number"] in EMPTY and r["artifact"] in EMPTY
        if placeholder and status == "未确立":
            continue                              # 空占位行，跳过

        # 数字必须有产物
        if r["number"] not in EMPTY:
            if r["artifact"] in EMPTY:
                errors.append("{} (L{}): 有数字但无产物 —— 凭印象填写的数字".format(rid, r["lineno"]))
            else:
                val, err = resolve(r["artifact"])
                if err:
                    errors.append("{} (L{}): {}".format(rid, r["lineno"], err))
                else:
                    m = re.search(r"-?\d+\.?\d*", r["number"])
                    if not m:
                        warns.append("{}: 数字列不是数值，跳过比对".format(rid))
                    else:
                        try:
                            if abs(float(val) - float(m.group())) > TOL:
                                errors.append(
                                    "{} (L{}): 表里写 {} 但产物是 {}".format(
                                        rid, r["lineno"], m.group(), val))
                            else:
                                ok += 1
                        except (TypeError, ValueError):
                            warns.append("{}: 产物值 {!r} 非数值".format(rid, val))

        # 可声称的额外卡点 (G4)
        if status == "可声称":
            if r["mdd"] not in ("是", "yes", "Y", "✓"):
                errors.append("{} (L{}): 状态=可声称 但 MDD? 列不是'是' (G1/G4)".format(rid, r["lineno"]))
            if r["control"] in EMPTY:
                errors.append("{} (L{}): 状态=可声称 但未记录任何有效对照 (G4)".format(rid, r["lineno"]))
            if r["correction"] in EMPTY:
                warns.append("{}: 状态=可声称 但未记录多重比较校正".format(rid))

    print("=== claims 审计 ===")
    print("登记 {} 条，数字对上产物 {} 处".format(len(rows), ok))
    for w in warns:
        print("  [warn] {}".format(w))
    for e in errors:
        print("  [FAIL] {}".format(e))
    print("")
    if errors:
        print("审计不通过：{} 处。修好之后才能写进正文。".format(len(errors)))
        return 1
    print("审计通过。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
