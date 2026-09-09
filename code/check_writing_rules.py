#!/usr/bin/env python3
"""写作与流程规范自检。

    python3 code/check_writing_rules.py

八项检查。前四项任何阶段都跑，后四项只在写作解冻后才有意义。
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(rel):
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return f.read()


def frozen():
    t = read("PROJECT.md") or ""
    m = re.search(r"##\s*写作冻结\s*\n+`?(\w+)`?", t)
    return (m.group(1).lower() == "true") if m else True


def main():
    fails, warns = [], []
    proj = read("PROJECT.md") or ""
    log = read("process.md") or ""

    # 1. 实验身份填满了吗 (G1/规则5)
    ident = re.search(r"## 实验身份.*?\n(\|.*?)\n\n", proj, re.S)
    if ident:
        blanks = [l for l in ident.group(1).splitlines()
                  if l.startswith("|") and re.match(r"\|[^|]+\|\s*\|", l)]
        if blanks:
            warns.append("实验身份表有 {} 项未填（base model / benchmark / MDD 缺一都不行）"
                         .format(len(blanks)))
    else:
        warns.append("PROJECT.md 找不到实验身份表")

    # 2. MDD 填了吗
    if not re.search(r"最小可分辨差异[^|]*\|\s*[\d.]", proj):
        fails.append("MDD 未填 (G1)。跑 code/mdd.py，填进 PROJECT.md 之前不许解读差值")

    # 3. Action 是否都有执行凭证 (G9)
    acts = re.split(r"^### Action ", log, flags=re.M)[1:]
    noev = []
    for a in acts:
        head = a.split("\n", 1)[0][:40]
        ev = re.search(r"\*\*Evidence\*\*.*?```(.*?)```", a, re.S)
        if not ev or not re.search(r"exit\s*:\s*\S", ev.group(1)):
            noev.append(head)
    if noev:
        fails.append("{} 条 Action 缺执行凭证 (G9)：{}".format(
            len(noev), ", ".join(noev[:3]) + ("..." if len(noev) > 3 else "")))

    # 4. 无凭证自述的高危措辞
    for pat, why in [(r"测试全过|全部测试通过|全量测试通过", "声称测试通过但需凭证"),
                     (r"顺带.{0,6}(评测|测了)", "'顺带做了评测'是已知失败模式，必须挂凭证"),
                     (r"应该(没问题|可以)", "推测性表述，需替换为凭证")]:
        for m in re.finditer(pat, log):
            seg = log[max(0, m.start() - 60):m.start() + 60].replace("\n", " ")
            if "exit" not in seg:
                warns.append("{}：…{}…".format(why, seg.strip()[:70]))

    # 5. 竞品差别填了吗
    comp = read("registry/competitors.md") or ""
    if comp.count("**和我们的差别**：\n") or re.search(r"\*\*和我们的差别\*\*：\s*$", comp, re.M):
        warns.append("competitors.md 有'和我们的差别'未填。填不出差别 = idea 已被做过")

    # 6-8. 写作解冻后才检查的
    if not frozen():
        spine = read("paper/spine.md")
        if spine is None:
            fails.append("写作已解冻但 paper/spine.md 不存在，跑 code/gen_spine.py")
        else:
            hard = [m.group() for m in re.finditer(r"(?<![\w.{])0\.\d{3,}(?![\w}])", spine)]
            if hard:
                fails.append("spine.md 有 {} 个手写数字（应为 {{id.field}} 占位符）：{}"
                             .format(len(hard), ", ".join(hard[:5])))
            if "{" in spine and "}" in spine:
                left = re.findall(r"\{[\w.]+\}", spine)
                if left:
                    fails.append("spine.md 有 {} 个未解析占位符：{}".format(
                        len(left), ", ".join(left[:5])))
        led = read("registry/claims.md") or ""
        if "可声称" not in led:
            fails.append("写作已解冻但 claims ledger 里没有任何'可声称'条目 (G7)")

    print("=== 写作/流程自检 ===")
    print("写作冻结：{}".format("是" if frozen() else "否"))
    for w in warns:
        print("  [warn] {}".format(w))
    for f in fails:
        print("  [FAIL] {}".format(f))
    print("")
    if fails:
        print("不通过：{} 项。".format(len(fails)))
        return 1
    print("通过（{} 项提醒）。".format(len(warns)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
