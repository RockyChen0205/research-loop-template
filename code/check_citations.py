#!/usr/bin/env python3
"""引用安全检查。重点不是格式，是**领域是否撞名**。

    python3 code/check_citations.py paper/refs.bib

缩写撞名是真实发生过的事故：一个 bib 条目每个字段都合法、
但指向的是同名不同领域的另一篇论文。格式检查抓不到这种，只有人核领域能抓到。
本脚本负责把需要人核的条目挑出来，并做能自动化的那部分（arXiv ID 年月 vs year 字段）。
"""
import os
import re
import sys

ARXIV_NEW = re.compile(r"(\d{2})(\d{2})\.\d{4,5}")


def parse_bib(text):
    entries = []
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,]+),", text):
        start = m.end()
        depth, i = 1, text.find("{", m.start())
        i += 1
        while i < len(text) and depth:
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
            i += 1
        body = text[start:i]
        fields = {}
        for fm in re.finditer(r"(\w+)\s*=\s*[{\"](.*?)[}\"]\s*[,\n]", body, re.S):
            fields[fm.group(1).lower()] = " ".join(fm.group(2).split())
        entries.append({"type": m.group(1), "key": m.group(2).strip(), "fields": fields})
    return entries


def main():
    if len(sys.argv) < 2:
        print("用法: python3 code/check_citations.py <file.bib>")
        return 1
    path = sys.argv[1]
    if not os.path.exists(path):
        print("找不到 {}".format(path))
        return 1
    with open(path, encoding="utf-8") as f:
        entries = parse_bib(f.read())

    fails, warns, manual = [], [], []
    seen = {}

    for e in entries:
        k, fl = e["key"], e["fields"]
        title = fl.get("title", "")

        for req in ("title", "author", "year"):
            if req not in fl:
                fails.append("{}: 缺 {} 字段".format(k, req))

        # arXiv ID 前四位是年月，可离线验 year
        eid = fl.get("eprint") or fl.get("archiveprefix") or ""
        blob = " ".join([eid, fl.get("journal", ""), fl.get("note", ""), fl.get("url", "")])
        am = ARXIV_NEW.search(blob)
        if am and "year" in fl:
            ay = 2000 + int(am.group(1))
            try:
                if abs(int(fl["year"]) - ay) > 1:
                    fails.append("{}: arXiv ID 指向 {} 年，但 year={}".format(k, ay, fl["year"]))
            except ValueError:
                warns.append("{}: year 字段非数字".format(k))

        # 撞名候选：标题里含全大写缩写的，必须人核领域
        for acro in re.findall(r"\b[A-Z][A-Za-z]*[A-Z][A-Za-z0-9-]*\b", title):
            if len(acro) >= 3 and acro.lower() not in ("the", "and"):
                manual.append((k, acro, title[:60]))
                break

        # 同标题不同 key
        norm = re.sub(r"\W+", "", title.lower())
        if norm and norm in seen:
            warns.append("{} 与 {} 标题相同，可能重复条目".format(k, seen[norm]))
        seen[norm] = k

    print("=== 引用检查 ===")
    print("条目 {} 个".format(len(entries)))
    for w in warns:
        print("  [warn] {}".format(w))
    for f_ in fails:
        print("  [FAIL] {}".format(f_))
    if manual:
        print("")
        print("以下 {} 条标题含缩写，**必须人工核对领域是否对得上**".format(len(manual)))
        print("（每个字段都合法而领域完全错的条目，格式检查抓不到）：")
        for k, acro, t in manual:
            print("  - {} [{}] {}".format(k, acro, t))
    print("")
    if fails:
        print("不通过：{} 项。".format(len(fails)))
        return 1
    print("自动检查通过。人工核领域那部分不能省。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
