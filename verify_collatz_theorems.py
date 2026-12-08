#!/usr/bin/env python3
"""
Computational Verification Suite for Collatz M-N Block & Cycle Formulations

Verifies across odd integers n in [1, 10000]:
  1. N-block strict descent: (3x + 1)/2^k < x for all odd x > 1, k >= 2.
  2. M-block finiteness & g, h lifting: M-block length == v_2(n + 1) - 1, and
     f_alpha(1) = 3^(alpha+1) - 2^(alpha+1).
  3. Cycle equation sanity checks (alpha = 0 -> (1, 4, 2); alpha = 1 examples).
  4. Table 1 trajectory benchmarks (n = 27, 281, 511, 703, 871, 6171).

Usage:
  python3 verify_collatz_theorems.py
"""

from __future__ import annotations


def v2(x: int) -> int:
    c = 0
    while x % 2 == 0:
        x //= 2
        c += 1
    return c


def cycle_n1(ks: list[int]) -> tuple[int, int]:
    alpha = len(ks) - 1
    num = 0
    s = 0
    for i in range(alpha + 1):
        if i > 0:
            s += ks[i - 1]
        num += (3 ** (alpha - i)) * (2 ** s)
    den = (2 ** sum(ks)) - (3 ** (alpha + 1))
    return num, den


def main() -> None:
    # 1 & 2. Verify M-block and N-block properties for odd n in [1, 10000]
    m_mismatches = 0
    n_failures = 0
    for n in range(1, 10001, 2):
        expected_alpha = v2(n + 1)
        cur = n
        m_len = 0
        while True:
            e = 3 * cur + 1
            if e % 4 == 0:
                break
            cur = e // 2
            m_len += 1
        if m_len != expected_alpha - 1:
            m_mismatches += 1
        e = 3 * cur + 1
        k = v2(e)
        nxt = e // (2 ** k)
        if cur > 1 and k >= 2 and not (nxt < cur):
            n_failures += 1

    print(f"[N-block Descent] odd n in [1, 10000]: failures={n_failures}")
    print(f"[M-block Length]  odd n in [1, 10000]: mismatches={m_mismatches}")

    # 3. Verify f_alpha(1) = 3^(alpha+1) - 2^(alpha+1)
    f_val = 1
    f_fail = 0
    for a in range(1, 21):
        f_val = 3 * f_val + (2 ** a)
        if f_val != (3 ** (a + 1)) - (2 ** (a + 1)):
            f_fail += 1
    print(f"[f_alpha(1) Formula] alpha=1..20: failures={f_fail}")

    # 4. Cycle equation checks
    print(f"[Cycle alpha=0, k=[2]]        n1 = {cycle_n1([2])[0]}/{cycle_n1([2])[1]}")
    print(f"[Cycle alpha=1, k=[1, 3]]     n1 = {cycle_n1([1, 3])[0]}/{cycle_n1([1, 3])[1]} (non-integer)")
    print(f"[Cycle alpha=1, k=[2, 2]]     n1 = {cycle_n1([2, 2])[0]}/{cycle_n1([2, 2])[1]} (reduces to 1)")

    # 5. Table 1 trajectory benchmarks
    print("[Table 1 Benchmarks]")
    for start in (27, 281, 511, 703, 871, 6171):
        cur = start
        steps = 0
        peak = cur
        while cur != 1:
            cur = cur // 2 if cur % 2 == 0 else 3 * cur + 1
            if cur > peak:
                peak = cur
            steps += 1
        v = v2(start + 1)
        print(f"  n={start:>4}: v2(n+1)={v}, init_M={v-1}, peak={peak:>7}, steps={steps:>3}")


if __name__ == "__main__":
    main()
