#!/usr/bin/env python3
"""Independent finite checks for the balanced-maximizer proof."""

from __future__ import annotations

import argparse
from itertools import permutations
from math import factorial


def popcount_sum(n: int) -> int:
    """Return B(n)=sum(s_2(r), r=0..n), with B(n)=0 for n<0."""
    if n < 0:
        return 0
    return sum(r.bit_count() for r in range(n + 1))


def binary_defect(a: int, b: int) -> int:
    """Return D(a,b), including the convention D(-1,t)=D(t,-1)=0."""
    if a < -1 or b < -1:
        raise ValueError("binary_defect accepts arguments greater than or equal to -1")
    if a == -1 or b == -1:
        return 0
    return popcount_sum(a + b + 1) - popcount_sum(a) - popcount_sum(b)


def balanced_index(i: int) -> int:
    """Return floor((i+1)/2), the conjectured maximizer for i>=2."""
    return (i + 1) // 2


def compute_x_full(max_n: int) -> tuple[list[int], list[list[int]]]:
    """Compute the recurrence directly and return values and all maximizers."""
    if max_n < 0:
        raise ValueError("max_n must be nonnegative")
    values = [0] * (max_n + 1)
    maximizers: list[list[int]] = [[] for _ in range(max_n + 1)]
    if max_n >= 1:
        values[1] = 1

    for i in range(2, max_n + 1):
        best = -1
        for k in range(1, balanced_index(i) + 1):
            candidate = k + values[k - 1] + values[i - k]
            if candidate > best:
                best = candidate
                maximizers[i] = [k]
            elif candidate == best:
                maximizers[i].append(k)
        values[i] = best
    return values, maximizers


def score(permutation: tuple[int, ...]) -> int:
    """Compute sum_i min_{j>i}|a_i-a_j| directly from the source definition."""
    total = 0
    for i in range(len(permutation) - 1):
        total += min(abs(permutation[i] - permutation[j])
                     for j in range(i + 1, len(permutation)))
    return total


def brute_force_S(n: int) -> int:
    """Find S(n) by enumerating all n! permutations of 1,...,n."""
    if n < 1:
        raise ValueError("n must be positive")
    return max(score(p) for p in permutations(range(1, n + 1)))


def S_closed(n: int) -> int:
    """Return B(n-2)+n-1 under the reduction stated in the source."""
    if n < 2:
        raise ValueError("the closed-form consequence is stated for n>=2")
    return popcount_sum(n - 2) + n - 1


def check_parity_identities(limit: int) -> None:
    """Check both B recurrences and all three D parity identities."""
    for m in range(limit + 1):
        assert popcount_sum(2 * m) == (
            popcount_sum(m) + popcount_sum(m - 1) + m
        )
        assert popcount_sum(2 * m + 1) == 2 * popcount_sum(m) + m + 1

    for u in range(limit + 1):
        for v in range(limit + 1):
            assert binary_defect(2 * u, 2 * v) == (
                binary_defect(u - 1, v) + binary_defect(u, v - 1) + 1
            )
            assert binary_defect(2 * u, 2 * v + 1) == (
                binary_defect(u, v) + binary_defect(u - 1, v)
            )
            assert binary_defect(2 * u + 1, 2 * v + 1) == (
                2 * binary_defect(u, v)
            )


def check_key_inequality(bound: int) -> None:
    """Check D(a,b)>=min(a,b)+1 for 0<=a,b<=bound."""
    for a in range(bound + 1):
        for b in range(bound + 1):
            defect = binary_defect(a, b)
            assert defect >= min(a, b) + 1, (a, b, defect)


def check_recurrence(max_n: int) -> int:
    """Check x_i=B(i), balanced optimality, and return the largest tie count."""
    values, maximizers = compute_x_full(max_n)
    for i, value in enumerate(values):
        assert value == popcount_sum(i), (i, value, popcount_sum(i))
        if i >= 2:
            assert balanced_index(i) in maximizers[i], (i, maximizers[i])
    return max((len(indices) for indices in maximizers), default=0)


def check_permutations(max_n: int) -> list[int]:
    """Check the closed form against direct exhaustive enumeration."""
    if max_n < 2:
        raise ValueError("permutation checking requires max_n>=2")
    values = []
    for n in range(2, max_n + 1):
        exhaustive = brute_force_S(n)
        closed = S_closed(n)
        assert exhaustive == closed, (n, exhaustive, closed)
        values.append(exhaustive)
    return values


def nonnegative(value: str) -> int:
    number = int(value)
    if number < 0:
        raise argparse.ArgumentTypeError("must be nonnegative")
    return number


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=nonnegative, default=2000,
                        help="check the full recurrence through this index")
    parser.add_argument("--parity-limit", type=nonnegative, default=100,
                        help="largest u,v,m in parity identity checks")
    parser.add_argument("--inequality-bound", type=nonnegative, default=160,
                        help="check D(a,b) for a,b up to this bound")
    parser.add_argument("--permutation-max-n", type=int, default=9,
                        choices=range(2, 10), metavar="N",
                        help="exhaustively enumerate permutations for 2<=n<=N")
    args = parser.parse_args()

    check_parity_identities(args.parity_limit)
    print(f"[ok] B and D parity identities through limit {args.parity_limit}")

    check_key_inequality(args.inequality_bound)
    print(f"[ok] key inequality for 0 <= a,b <= {args.inequality_bound}")

    largest_tie_count = check_recurrence(args.max_n)
    print(f"[ok] x_i=B(i) and balanced maximizers for 0 <= i <= {args.max_n}")
    print(f"     largest number of maximizers at one index: {largest_tie_count}")

    values = check_permutations(args.permutation_max_n)
    checked = sum(factorial(n) for n in range(2, args.permutation_max_n + 1))
    print(f"[ok] exhaustive permutation scores for 2 <= n <= {args.permutation_max_n}")
    print(f"     S_2,...,S_{args.permutation_max_n}: {values}")
    print(f"     permutations scored: {checked:,}")
    print("All checks passed.")


if __name__ == "__main__":
    main()
