#!/usr/bin/env python3
"""最小可分辨差异 (MDD)。跑对比实验之前先跑这个 —— 见 docs/gates.md G1。

MDD 是"在这个题量和这个准确率水平下，多大的差值才可能被分辨出来"。
小于 MDD 的差值不许解读，无论它来自多干净的产物。

    python3 code/mdd.py --n 300 --p 0.55
    python3 code/mdd.py --n 300 --p 0.55 --paired --discordance 0.30
    python3 code/mdd.py --n 923 --p 0.62 --paired --target 0.03   # 反解需要多少题
"""
import argparse
import math

# 正态分位数，够用的有理逼近 (Abramowitz-Stegun 26.2.23)
def _z(p):
    if not 0.0 < p < 1.0:
        raise ValueError("p must be in (0,1)")
    if p < 0.5:
        return -_z(1.0 - p)
    t = math.sqrt(-2.0 * math.log(1.0 - p))
    num = 2.515517 + 0.802853 * t + 0.010328 * t * t
    den = 1.0 + 1.432788 * t + 0.189269 * t * t + 0.001308 * t ** 3
    return t - num / den


def mdd_unpaired(n, p, alpha, power):
    """两组独立样本、各 n 个，基线准确率 p。"""
    return (_z(1 - alpha / 2) + _z(power)) * math.sqrt(2.0 * p * (1.0 - p) / n)


def mdd_paired(n, discordance, alpha, power):
    """同一批 n 道题、两个臂都答（配对）。discordance = 两臂答案不一致的比例。

    配对设计的效率完全取决于 discordance：两臂高度一致时很小的差值也能分辨，
    两臂各答各的时它退化成接近独立设计。所以这个数要从产物里量出来，别猜。
    """
    return (_z(1 - alpha / 2) + _z(power)) * math.sqrt(discordance / n)


def n_for_target(target, p, alpha, power, paired, discordance):
    """反解：想分辨 target 大小的差值，至少需要多少样本。"""
    k = (_z(1 - alpha / 2) + _z(power)) ** 2
    var = discordance if paired else 2.0 * p * (1.0 - p)
    return math.ceil(k * var / (target ** 2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, required=True, help="样本量（题量）")
    ap.add_argument("--p", type=float, default=0.5, help="基线准确率")
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--power", type=float, default=0.80)
    ap.add_argument("--paired", action="store_true", help="同题多臂（推荐）")
    ap.add_argument("--discordance", type=float, default=None,
                    help="配对时两臂不一致比例。不给则用 2*p*(1-p) 作保守估计")
    ap.add_argument("--target", type=float, default=None,
                    help="反解：想分辨这么大的差值需要多少题")
    a = ap.parse_args()

    disc = a.discordance
    guessed = disc is None
    if guessed:
        disc = min(1.0, 2.0 * a.p * (1.0 - a.p))

    if a.paired:
        m = mdd_paired(a.n, disc, a.alpha, a.power)
        kind = "配对"
    else:
        m = mdd_unpaired(a.n, a.p, a.alpha, a.power)
        kind = "独立"

    print("口径      : {} / n={} / p={} / alpha={} / power={}".format(
        kind, a.n, a.p, a.alpha, a.power))
    if a.paired:
        print("discordance: {:.4f}{}".format(disc, "  (估计值，建议从产物量出真值)" if guessed else ""))
    print("MDD       : {:.4f}".format(m))
    print("")
    print("=> 小于 {:.4f} 的差值不得解读，标记为不可讨论 (G1)。".format(m))
    print("=> 把这个数填进 PROJECT.md 的实验身份表。")

    if a.target is not None:
        need = n_for_target(a.target, a.p, a.alpha, a.power, a.paired, disc)
        print("")
        print("想分辨 {:.4f} 的差值，至少需要 {} 个样本（当前 {}）。".format(
            a.target, need, a.n))
        if need > a.n:
            print("=> 题量不够。先扩题量，不要先跑方法。")


if __name__ == "__main__":
    main()
