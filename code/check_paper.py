#!/usr/bin/env python3
"""LaTeX 正文的投稿前检查。查的是**低级错误**，不是文笔。

    python3 code/check_paper.py paper/main.tex

这些错误的共同点：审稿人一眼看得到，而且看到就会降低对整篇的信任。
每一条都便宜到不该靠人记着，所以放进脚本。
"""
import os
import re
import sys

VECTOR = (".pdf", ".eps", ".svg")
RASTER = (".png", ".jpg", ".jpeg", ".bmp", ".gif")

# 断言性措辞：出现时该句必须有 \cite 或数字支撑
ASSERTIVE = re.compile(
    r"\b(clearly|obviously|it is well[- ]known|undoubtedly|"
    r"significantly better|dramatically|drastically|"
    r"the best|state[- ]of[- ]the[- ]art by a large margin)\b", re.I)

ABBREV = re.compile(r"\b(e\.g|i\.e|et al|cf|vs|Fig|Eq|Tab|Sec|App|Ref|approx|resp)\.$")


def strip_comments(text):
    """去掉 % 注释，保留 \\% 转义。行数不变，方便报行号。"""
    out = []
    for line in text.split("\n"):
        i, esc = None, False
        for j, ch in enumerate(line):
            if esc:
                esc = False
                continue
            if ch == "\\":
                esc = True
            elif ch == "%":
                i = j
                break
        out.append(line if i is None else line[:i])
    return "\n".join(out)


def block(text, env):
    m = re.search(r"\\begin\{" + env + r"\}(.*?)\\end\{" + env + r"\}", text, re.S)
    if m:
        return m.group(1), text[:m.start()].count("\n") + 1
    m = re.search(r"\\" + env + r"\b(.*?)(?=\\section|\\input|\Z)", text, re.S)
    return (m.group(1), text[:m.start()].count("\n") + 1) if m else (None, 0)


def main():
    if len(sys.argv) < 2:
        print("用法: python3 code/check_paper.py <main.tex>")
        return 1
    path = sys.argv[1]
    if not os.path.exists(path):
        print("找不到 {}".format(path))
        return 1
    with open(path, encoding="utf-8") as f:
        raw = f.read()
    text = strip_comments(raw)
    lines = text.split("\n")

    fails, warns = [], []

    # 1. abstract 里不能有 citation
    abs_text, abs_line = block(text, "abstract")
    if abs_text is None:
        warns.append("找不到 abstract 环境")
    else:
        for m in re.finditer(r"\\cite[a-z]*\{([^}]*)\}", abs_text):
            fails.append("L{}: abstract 里有 citation（{}）。投稿硬规则，删掉或改述"
                         .format(abs_line + abs_text[:m.start()].count("\n"), m.group(1)))
        # 2. abstract 必须自足：不能前向引用正文
        for m in re.finditer(r"(\\ref\{[^}]*\}|\b(?:Section|Sec\.|Table|Tab\.|Figure|Fig\.)~?\s*\\?\d*)",
                             abs_text):
            fails.append("L{}: abstract 引用了正文位置（{}）。abstract 常被单独阅读，"
                         "必须在其他部分全被遮住时也读得懂".format(
                             abs_line + abs_text[:m.start()].count("\n"),
                             m.group(1).strip()[:24]))

    # 3. 插图必须矢量
    for i, line in enumerate(lines, 1):
        for m in re.finditer(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", line):
            f_ = m.group(1)
            ext = os.path.splitext(f_)[1].lower()
            if ext in RASTER:
                fails.append("L{}: {} 是位图。论文可能投在大屏上展示，位图会糊；"
                             "改用 {}".format(i, f_, "/".join(VECTOR)))
            elif ext and ext not in VECTOR:
                warns.append("L{}: {} 扩展名不认识，确认是矢量格式".format(i, f_))

    # 4. 破折号
    for i, line in enumerate(lines, 1):
        for m in re.finditer(r"—|(?<!-)---(?!-)", line):
            warns.append("L{}: 有破折号（{}）。AI 味重，改写成完整句或用逗号"
                         .format(i, m.group()))

    # 5. 一句一行（方便监督者按行号指问题）
    multi = []
    for i, line in enumerate(lines, 1):
        s = line.strip()
        if not s or s.startswith("\\") or "$" in s:
            continue
        for m in re.finditer(r"(?<=[a-z0-9\)])\.\s+(?=[A-Z\\])", line):
            head = line[:m.start() + 1].strip()
            if ABBREV.search(head):
                continue
            multi.append(i)
            break
    if multi:
        warns.append("{} 行有多个句子，应一句一行（便于按行号定位问题）：L{}".format(
            len(multi), ", L".join(str(x) for x in multi[:8])
            + ("..." if len(multi) > 8 else "")))

    # 6. 附录每章在正文要有引用
    am = re.search(r"\\appendix\b", text)
    if am:
        body, app = text[:am.start()], text[am.start():]
        labels = re.findall(r"\\label\{([^}]+)\}", app)
        refs = set(re.findall(r"\\(?:ref|autoref|Cref|cref)\{([^}]+)\}", body))
        orphan = [l for l in labels if l not in refs]
        if orphan:
            warns.append("附录有 {} 个 label 正文没引用：{}。"
                         "附录每章尽量在正文有落点，否则审稿人不会翻".format(
                             len(orphan), ", ".join(orphan[:5])))

    # 7. 断言性措辞是否有支撑
    for i, line in enumerate(lines, 1):
        m = ASSERTIVE.search(line)
        if m and not re.search(r"\\cite|\d", line):
            warns.append("L{}: \"{}\" 是结论性措辞但本行无 cite 也无数字。"
                         "结论要有已发表工作或自己实验支撑".format(i, m.group()))

    print("=== 投稿前检查：{} ===".format(path))
    print("{} 行".format(len(lines)))
    for w in warns:
        print("  [warn] {}".format(w))
    for f_ in fails:
        print("  [FAIL] {}".format(f_))
    print("")
    if fails:
        print("不通过：{} 项。".format(len(fails)))
        return 1
    print("通过（{} 项提醒）。判断题部分见 docs/writing.md，脚本查不了。".format(len(warns)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
