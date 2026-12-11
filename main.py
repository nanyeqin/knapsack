# 0/1 Knapsack Blitz: exact solver, Python 3.13 stdlib only.
#
# Reads the batch from /input/<id>.in, writes answers to /output/<id>.out.
# (stdin is closed and stdout is not read, per the task rules.)
#
# Per case, after dropping items heavier than W and items of value 0:
#   - every usable item fits  -> sum of values
#   - otherwise pick the cheapest exact method the case's bound allows:
#     DP over capacities (n*W small), DP over values (n*total value small),
#     meet in the middle (n <= 30), or a dominance-pruned Pareto frontier
#     as a safety net. All four are exact; nothing here is a heuristic.
# The two DPs use slice assignment with list comprehensions over zipped
# slices, which is much faster than an explicit per-cell Python loop.

import os
from bisect import bisect_right

INF = 1 << 62


def _dp_capacity(items, W):
    # dp[w] = best value with capacity exactly w (at most). Classic 0/1 DP.
    dp = [0] * (W + 1)
    for wi, vi in items:
        # RHS is evaluated before assignment, so it reads the old dp.
        dp[wi:] = [a if a >= b else b for a, b in
                   zip(dp[wi:], (x + vi for x in dp[:W + 1 - wi]))]
    return dp[W]


def _dp_value(items, total_v, W):
    # dp[v] = least weight achieving value v. Answer is the largest v
    # whose least weight fits in W.
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for wi, vi in items:
        dp[vi:] = [a if a <= b else b for a, b in
                   zip(dp[vi:], (x + wi for x in dp[:total_v + 1 - vi]))]
    ans = 0
    for v in range(total_v, -1, -1):
        if dp[v] <= W:
            ans = v
            break
    return ans


def _meet_in_middle(items, W):
    n = len(items)
    half = n // 2
    left = [(0, 0)]
    for wi, vi in items[:half]:
        left += [(w + wi, v + vi) for w, v in left if w + wi <= W]
    right = [(0, 0)]
    for wi, vi in items[half:]:
        right += [(w + wi, v + vi) for w, v in right if w + wi <= W]
    right.sort()
    # Prune right to strictly increasing values; keep weights list for bisect.
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    # Prune left the same way: drop any pair dominated by another pair
    # with weight <= and value >=.
    left.sort()
    lw = []
    lv = []
    best = -1
    for w, v in left:
        if v > best:
            best = v
            lw.append(w)
            lv.append(v)
    ans = 0
    for w, v in zip(lw, lv):
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            tot = v + rv[i]
            if tot > ans:
                ans = tot
    return ans


def _pareto(items, W):
    # Frontier of (weight, value) pairs, no pair dominated by another.
    # Both frontier and the new pairs are weight-sorted, so merge them
    # linearly instead of re-sorting the merged list on every item.
    frontier = [(0, 0)]
    for wi, vi in items:
        new = [(w + wi, v + vi) for w, v in frontier if w + wi <= W]
        if not new:
            continue
        merged = []
        i = j = 0
        nf, nn = len(frontier), len(new)
        while i < nf and j < nn:
            fw, fv = frontier[i]
            nw, nv = new[j]
            if fw < nw or (fw == nw and fv >= nv):
                merged.append(frontier[i])
                i += 1
            else:
                merged.append(new[j])
                j += 1
        merged.extend(frontier[i:])
        merged.extend(new[j:])
        pruned = []
        best = -1
        for w, v in merged:
            if v > best:
                best = v
                pruned.append((w, v))
        frontier = pruned
    return frontier[-1][1] if frontier else 0


def _solve_case(items, W):
    # items: list of (weight, value) with weight <= W and value > 0.
    n = len(items)
    if n == 0 or W == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    cap_cost = n * W
    val_cost = n * total_v
    if cap_cost <= 2000000 and cap_cost <= val_cost:
        return _dp_capacity(items, W)
    if val_cost <= 2000000:
        return _dp_value(items, total_v, W)
    if n <= 30:
        return _meet_in_middle(items, W)
    return _pareto(items, W)


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    t = nums[0]
    idx = 1
    out = []
    for _ in range(t):
        if idx >= len(nums):
            break
        n = nums[idx]
        W = nums[idx + 1]
        idx += 2
        items = []
        for _ in range(n):
            w = nums[idx]
            v = nums[idx + 1]
            idx += 2
            if w <= W and v > 0:
                items.append((w, v))
        out.append(str(_solve_case(items, W)))
    return "\n".join(out) + ("\n" if out else "")


def main():
    in_dir = "/input"
    out_dir = "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    result = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(result)


if __name__ == "__main__":
    main()
