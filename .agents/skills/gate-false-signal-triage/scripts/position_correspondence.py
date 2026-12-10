"""污染归因：位置级对应 + 撞档位置继承 + 分层置换检验。

只读：不修改任何文件。

用法：
    # 两侧各一个 JSON（{"units": {"1": "全景", "2": "中景", ...}} 或同构 dict）
    python position_correspondence.py --upstream upstream.json --model model.json

    # 或直接给两个同长度序列（逗号分隔）
    python position_correspondence.py --seq-a "全景,中景,特写" --seq-b "全景,中景,近景"

    # 带分组（分层置换必需）
    python position_correspondence.py --seq-a "..." --seq-b "..." --groups "1,1,1,2,2,2"

    # 只报分布不报位置（用于对照「分布相同≠泄漏」）
    python position_correspondence.py --seq-a "..." --seq-b "..." --distribution-only

设计要点（见 SKILL.md §5）：
  - 位置级对应与分布相似度**分开报**，绝不混为一谈
  - 「分布相同」是最弱证据；「撞档位置继承」是最强证据
  - 置换检验在**分组内部**打乱配对，保留两侧边缘分布与组内位置集合
  - 偏离幅度按档位差统计：有差异不等于独立，±2 档内属锚定式微调
  - 结论必须带证据类型标注，且写明「哪类证据会推翻本结论」

输出里的 `verdict` 只是**证据强度**的机械映射，不是最终归因——
最终归因须由人结合 C3 的四组证据（上游暗示词 / 源材料同类词 / 同行暴露 / 位置继承）判定。
"""

import argparse
import json
import random
import sys
from collections import Counter
from pathlib import Path

# ---------------------------------------------------------------------------
# 档位表：用于算「偏离幅度」。未登记的取值按原样比较（差值记为 None）。
# 顺序敏感：新增档位时按由松到紧排列。
# ---------------------------------------------------------------------------
DEFAULT_LADDER = [
    "大远景", "大全景", "全景", "中全景", "中景", "中近景", "近景", "特写", "面部特写",
]


def load_seq(path: str) -> list:
    """从 JSON 读序列。支持 {"units": {k: v}} / {k: v} / 裸 list。"""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(data, dict):
        if "units" in data and isinstance(data["units"], dict):
            data = data["units"]
        keys = sorted(data, key=lambda k: (len(k), k))
        return [data[k] for k in keys]
    if isinstance(data, list):
        return data
    raise SystemExit(f"无法解析序列：{path}")


def parse_seq(s: str) -> list:
    return [x.strip() for x in s.split(",") if x.strip()]


def build_ladder(extra: str | None) -> dict:
    ladder = list(DEFAULT_LADDER)
    if extra:
        ladder = [x.strip() for x in extra.split(",") if x.strip()]
    return {name: i for i, name in enumerate(ladder)}


def degenerate_warning(a: list, b: list) -> str | None:
    """检测置换检验是否退化。

    当某一取值占比过高（如 39/40 都是「固定」）时，任何置换都会得到
    几乎相同的一致数，p 值恒趋于 1 —— **此时 p 值不携带信息**，
    必须改用「非多数取值的出现位置」作为判据。
    """
    n = min(len(a), len(b))
    if n == 0:
        return None
    for seq, name in ((a, "上游"), (b, "模型")):
        top = Counter(seq[:n]).most_common(1)[0]
        if top[1] / n >= 0.8:
            return (
                f"⚠️ 置换检验退化：{name}中「{top[0]}」占 {top[1]}/{n} = "
                f"{top[1]/n:.0%}（≥80%）。\n"
                f"   任何置换都必然得到几乎相同的一致数 ⇒ **p 值恒趋于 1，不携带信息**。\n"
                f"   改用「非多数取值的位置」判污染：见下方 [2b]。"
            )
    return None


def minority_positions(a: list, b: list) -> dict:
    """非多数取值的位置对比——退化分布下的替代判据。

    多数取值（如「固定」）的位置没有信息量；少数取值（推近/拉远/摇）
    的位置才是判据。若少数取值出现在同一单元 ⇒ 泄漏；位置不同 ⇒ 模型倾向。
    """
    n = min(len(a), len(b))
    out = {}
    for seq, name in ((a, "上游"), (b, "模型")):
        cnt = Counter(seq[:n])
        if not cnt:
            out[name] = {"majority": None, "minority": []}
            continue
        maj = cnt.most_common(1)[0][0]
        minority = [(i + 1, v) for i, v in enumerate(seq[:n]) if v != maj]
        out[name] = {"majority": maj, "minority": minority}
    return out


def position_correspondence(a: list, b: list) -> tuple:
    """逐单元配对比较。返回 (一致位置列表, 不一致位置列表)。"""
    n = min(len(a), len(b))
    same = [i for i in range(n) if a[i] == b[i]]
    diff = [i for i in range(n) if a[i] != b[i]]
    return same, diff


def clash_positions(seq: list) -> set:
    """相邻单元取值相同的「撞档」位置集合（i 表示 i 与 i+1 撞档）。"""
    return {i for i in range(len(seq) - 1) if seq[i] == seq[i + 1]}


def drift_profile(a: list, b: list, ladder: dict) -> dict:
    """偏离幅度分布：±k 档内 / 跨 3 档以上。这是「锚定式微调」的核心判据。"""
    buckets: Counter = Counter()
    unranked = []
    for i in range(min(len(a), len(b))):
        if a[i] == b[i]:
            continue
        la, lb = ladder.get(a[i]), ladder.get(b[i])
        if la is None or lb is None:
            unranked.append((i, a[i], b[i]))
            continue
        d = abs(la - lb)
        buckets[f"±{d}档" if d <= 2 else "跨3档以上"] += 1
    return {"buckets": dict(buckets), "unranked": unranked}


def distribution_similarity(a: list, b: list) -> dict:
    """分布层面的相似度（**弱证据**，单看它判不了泄漏）。"""
    ca, cb = Counter(a), Counter(b)
    keys = set(ca) | set(cb)
    inter = sum(min(ca[k], cb[k]) for k in keys)
    union = sum(max(ca[k], cb[k]) for k in keys)
    return {
        "a": dict(ca),
        "b": dict(cb),
        "overlap": inter,
        "jaccard_weighted": round(inter / union, 4) if union else 0.0,
    }


def stratified_permutation(a: list, b: list, groups: list, n: int, seed: int) -> tuple:
    """分组内部打乱配对的置换检验。

    保留两侧边缘分布、分组组成与组内位置集合——单纯按边缘分布抽样
    会被质疑「未控制组内位置约束」。
    返回 (实测一致数, 达到或超过实测值的次数, p 值)。
    """
    if not groups:
        groups = ["_all"] * len(a)
    idx_by_g: dict = {}
    for i, g in enumerate(groups):
        idx_by_g.setdefault(g, []).append(i)

    m = min(len(a), len(b))
    obs = sum(1 for i in range(m) if a[i] == b[i])

    rng = random.Random(seed)
    hits = 0
    for _ in range(n):
        perm = list(range(len(b)))
        for idxs in idx_by_g.values():
            shuffled = idxs[:]
            rng.shuffle(shuffled)
            for src, dst in zip(idxs, shuffled):
                perm[src] = dst
        cnt = sum(1 for i in range(m) if a[i] == b[perm[i]])
        if cnt >= obs:
            hits += 1
    return obs, hits, hits / n if n else 0.0


def verdict(pos_rate: float, dist: dict, clash_inherit: bool,
            drift: dict, p: float, distribution_only: bool,
            n_units: int, n_perm: int) -> tuple:
    """证据强度 → 结论标签。返回 (标签, 依据, 推翻条件)。

    判据优先级（高 → 低）：
      1. distribution_only      ⇒ 只报分布，不给位置结论
      2. 小样本（n_units < 10） ⇒ 位置对应率不可靠，降级为「需扩样本」
      3. p 不显著               ⇒ 位置对应可由偶然产生，不判泄漏（**优先于高对应率**）
      4. 位置对应率 ≥90% 且撞档继承 ⇒ 强证据
      5. 位置对应率 ≥50% 且偏离全在 ±2 档 ⇒ 锚定式污染
      6. 其余                    ⇒ 证据不足

    为什么 p 值优先于对应率？ 6 单元里 5 个取值相同、1 个唯一值时，
    位置对应率可以是 100% 而 p 高达 0.34——**高对应率在小样本下不携带信息**。
    反过来，p 显著而对应率中等，说明对应关系确实强于偶然。
    """
    if distribution_only:
        return (
            "分布相似·位置未验",
            "仅比较了分布（弱证据）",
            "补位置级配对后若逐条对应成立，本结论作废",
        )

    if n_units < 10:
        return (
            "样本过小·需扩样本",
            f"仅 {n_units} 个可观测单元（< 10），位置对应率 {pos_rate:.1%} 不携带信息",
            "扩到 ≥10 单元后重跑；若 p 显著且对应率 ≥90%，改判泄漏",
        )

    if p > 0.05:
        return (
            "位置对应不成立·倾向模型自身倾向",
            f"位置对应 {pos_rate:.1%} 但置换检验 p={p:.5f} 不显著"
            f"（{n_perm} 次置换）",
            "若补充证据显示上游含同类暗示词或同行暴露，应重判为泄漏",
        )

    if clash_inherit and pos_rate >= 0.9:
        return (
            "位置级泄漏（强证据）",
            f"位置对应 {pos_rate:.1%}、撞档位置继承、p={p:.5f} 显著",
            "干净输入重跑后若位置对应率显著下降，本结论作废",
        )

    if pos_rate >= 0.9:
        return (
            "位置级泄漏（强证据）",
            f"位置对应 {pos_rate:.1%}（≥90%）、p={p:.5f} 显著",
            "干净输入重跑后若位置对应率显著下降，本结论作废",
        )

    close = sum(v for k, v in drift["buckets"].items() if k != "跨3档以上")
    far = drift["buckets"].get("跨3档以上", 0)
    if pos_rate >= 0.5 and far == 0 and close > 0:
        return (
            "锚定式污染（中强证据）",
            f"位置对应 {pos_rate:.1%}、偏离 {close} 条全在 ±2 档内、0 条跨 3 档、"
            f"p={p:.5f} 显著",
            "若偏离幅度呈宽分布（跨 3 档以上出现），应改判为独立判断",
        )

    return (
        "证据不足·需补 C3 四组证据",
        f"位置对应 {pos_rate:.1%}、p={p:.5f}",
        "补齐上游暗示词 / 源材料同类词 / 同行暴露 / 位置继承后重判",
    )


def main() -> None:
    ap = argparse.ArgumentParser(description="污染归因：位置级对应与分层置换（只读）")
    ap.add_argument("--upstream", help="上游产物序列 JSON")
    ap.add_argument("--model", help="模型输出序列 JSON")
    ap.add_argument("--seq-a", help="上游序列（逗号分隔）")
    ap.add_argument("--seq-b", help="模型序列（逗号分隔）")
    ap.add_argument("--groups", help="分组标签（逗号分隔，与序列等长）")
    ap.add_argument("--ladder", help="档位表（逗号分隔，由松到紧）")
    ap.add_argument("--n", type=int, default=20000, help="置换次数（默认 20000）")
    ap.add_argument("--seed", type=int, default=20261210, help="随机种子（保证可复现）")
    ap.add_argument("--distribution-only", action="store_true",
                    help="只报分布不报位置（用于对照「分布相同≠泄漏」）")
    args = ap.parse_args()

    if args.upstream and args.model:
        a, b = load_seq(args.upstream), load_seq(args.model)
    elif args.seq_a and args.seq_b:
        a, b = parse_seq(args.seq_a), parse_seq(args.seq_b)
    else:
        ap.error("需给 --upstream/--model 或 --seq-a/--seq-b")

    groups = parse_seq(args.groups) if args.groups else []
    if groups and len(groups) != min(len(a), len(b)):
        sys.exit(f"分组长度 {len(groups)} 与序列长度 {min(len(a), len(b))} 不符")

    ladder = build_ladder(args.ladder)
    same, diff = position_correspondence(a, b)
    n_units = min(len(a), len(b))
    pos_rate = len(same) / n_units if n_units else 0.0

    dist = distribution_similarity(a, b)
    drift = drift_profile(a, b, ladder)
    ca, cb = clash_positions(a), clash_positions(b)
    clash_inherit = bool(ca and cb and ca == cb)

    if not args.distribution_only:
        obs, hits, p = stratified_permutation(a, b, groups, args.n, args.seed)
    else:
        obs, hits, p = len(same), 0, 1.0

    label, basis, falsify = verdict(
        pos_rate, dist, clash_inherit, drift, p, args.distribution_only,
        n_units, args.n,
    )

    print("=" * 64)
    print("污染归因分诊（只读）")
    print("=" * 64)
    print(f"  可观测单元数：{n_units}（上游 {len(a)} / 模型 {len(b)}）")
    if len(a) != len(b):
        print(f"  ⚠️ 两侧长度不同，仅比对前 {n_units} 个单元")
    print()
    print("[1] 位置级对应（强证据）")
    print(f"    一致 {len(same)} / {n_units} = {pos_rate:.1%}")
    if diff:
        print(f"    不一致位置：{diff[:12]}{' ...' if len(diff) > 12 else ''}")
    print()
    print("[2] 撞档位置继承（最强证据）")
    print(f"    上游撞档位置：{sorted(ca) or '无'}")
    print(f"    模型撞档位置：{sorted(cb) or '无'}")
    print(f"    逐位置相同：{'✅ 是' if clash_inherit else '❌ 否'}")
    print()

    deg = degenerate_warning(a, b)
    if deg:
        print("[2a] 置换检验退化告警")
        for line in deg.splitlines():
            print(f"    {line}")
        print()
        mp = minority_positions(a, b)
        print("[2b] 少数取值位置对比（退化时的替代判据）")
        for name in ("上游", "模型"):
            info = mp[name]
            print(f"    {name}多数取值：「{info['majority']}」")
            print(f"    {name}少数取值位置（单元号）：{info['minority'] or '无'}")
        up_min = {p for p, _ in mp["上游"]["minority"]}
        md_min = {p for p, _ in mp["模型"]["minority"]}
        if up_min and md_min:
            if up_min == md_min:
                print("    ✅ 少数取值位置完全相同 ⇒ 判泄漏（位置级强证据）")
            elif up_min & md_min:
                print(f"    ⚠️ 部分重合 {sorted(up_min & md_min)} ⇒ 需补 C3 四组证据")
            else:
                print("    ❌ 少数取值位置不同 ⇒ 判模型自身倾向，不得写成泄漏")
                print(f"       上游在 {sorted(up_min)}，模型在 {sorted(md_min)}")
        else:
            print("    ⚠️ 至少一侧无少数取值，无法用位置判污染")
        print()
    print("[3] 偏离幅度分布（判「锚定式微调」vs「独立判断」）")
    if drift["buckets"]:
        for k, v in sorted(drift["buckets"].items()):
            print(f"    {k}：{v} 条")
    else:
        print("    无偏离")
    if drift["unranked"]:
        print(f"    ⚠️ 未登记档位 {len(drift['unranked'])} 条（按原样比较，未算档差）")
        for i, x, y in drift["unranked"][:5]:
            print(f"       单元{i}：上游「{x}」/ 模型「{y}」")
    print()
    print("[4] 分布相似度（弱证据·单看它判不了泄漏）")
    print(f"    加权 Jaccard：{dist['jaccard_weighted']}")
    print(f"    上游分布：{dist['a']}")
    print(f"    模型分布：{dist['b']}")
    print()
    if not args.distribution_only:
        print("[5] 分层置换检验")
        print(f"    分组：{len(set(groups)) if groups else 1} 组"
              f"（{'组内打乱' if groups else '未分组=整体打乱'}）")
        print(f"    实测一致数：{obs}")
        print(f"    置换 {args.n} 次中 ≥ 实测值的次数：{hits}")
        print(f"    p 值：{p:.5f}（seed={args.seed}）")
        if not groups:
            print("    ⚠️ 未给 --groups：整体打乱不控制组内位置约束，结论偏乐观")
        if deg:
            print("    ⚠️ **本 p 值因分布退化而不携带信息**，判污染请用 [2b] 少数取值位置")
        print()
    print("=" * 64)
    print(f"证据强度：{label}")
    print(f"依据：{basis}")
    print(f"推翻条件：{falsify}")
    print("=" * 64)
    print()
    print("⚠️ 本脚本只做机械分诊。最终归因须补 C3 四组证据：")
    print("   ① 上游正文暗示词（尺度/占画幅/全身/半身等）应为 0")
    print("   ② 源材料同类术语应为 0")
    print("   ③ 同行暴露（景别与运镜是否同字段）")
    print("   ④ 位置继承（本脚本已测）")
    print("   四组同时成立才能排除「内容驱动」替代解释。")


if __name__ == "__main__":
    main()
