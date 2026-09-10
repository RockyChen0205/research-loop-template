#!/usr/bin/env python3
"""追加一条 lesson 到 LESSONS.md 索引，并建好细节文件的骨架。

    python3 code/new_lesson.py "管道退出码不是命令退出码" pipe-exit-code-masks-failure

准入判据（脚本不替你判，但每次都提示一遍）：
这条错如果不写下来，换一个课题还会不会再犯一次？不会就不该进索引。
"""
import argparse
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(ROOT, "lessons", "LESSONS.md")
DETAIL_DIR = os.path.join(ROOT, "lessons", "details")

MARKER = "<!-- ↑ 新条目追加在这里。编号连续，一条一行，详情另开文件。 -->"

DETAIL_TPL = """# {title}

**触发场景**：<在什么情况下会遇到这类问题。写得具体，让人能认出自己正身处其中。>

**错在哪**：<当时的错误做法，以及为什么当时看起来是对的。>

**正确做法**：<可直接照抄的命令或步骤。>

**为什么值得记**：<这条为什么跨课题复用，不是一次性的排查记录。>

**相关卡点**：<G1–G9 里哪一条，或写"无"。>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("title", help="一行摘要的标题部分")
    ap.add_argument("slug", help="细节文件名，kebab-case，不带 .md")
    a = ap.parse_args()

    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a.slug):
        print("slug 必须是 kebab-case 小写：{}".format(a.slug))
        return 1
    if not os.path.exists(INDEX):
        print("找不到 {}".format(INDEX))
        return 1

    with open(INDEX, encoding="utf-8") as f:
        text = f.read()

    if a.slug in text:
        print("索引里已有 {}，去改那一条而不是新开一条。".format(a.slug))
        return 1

    ns = [int(m) for m in re.findall(r"^(\d+)\. \*\*", text, re.M)]
    n = max(ns) + 1 if ns else 1

    entry = ("{n}. **{title}**：<一句话说清判据和正确做法。超过一行就搬进细节文件。>\n"
             "   - 详情：`lessons/details/{slug}.md`\n\n").format(
                 n=n, title=a.title, slug=a.slug)

    if MARKER not in text:
        print("索引里找不到追加标记，请手工检查 LESSONS.md")
        return 1
    text = text.replace(MARKER, entry + MARKER, 1)
    with open(INDEX, "w", encoding="utf-8") as f:
        f.write(text)

    detail = os.path.join(DETAIL_DIR, a.slug + ".md")
    if not os.path.exists(detail):
        os.makedirs(DETAIL_DIR, exist_ok=True)
        with open(detail, "w", encoding="utf-8") as f:
            f.write(DETAIL_TPL.format(title=a.title))

    print("已追加 Lesson {}：{}".format(n, a.title))
    print("细节文件：lessons/details/{}.md".format(a.slug))
    print("")
    print("先自问一遍：这条错不写下来，换一个课题还会再犯吗？")
    print("答'不会'就把它删掉，改写进 process.md 的对应 Action。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
