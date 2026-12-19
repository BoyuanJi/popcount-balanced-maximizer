from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from verify import (  # noqa: E402
    S_closed,
    balanced_index,
    binary_defect,
    brute_force_S,
    compute_x_full,
    popcount_sum,
    score,
)


class PopcountSumTests(unittest.TestCase):
    def test_small_values(self) -> None:
        self.assertEqual(
            [popcount_sum(i) for i in range(11)],
            [0, 1, 2, 4, 5, 7, 9, 12, 13, 15, 17],
        )

    def test_negative_convention(self) -> None:
        self.assertEqual(popcount_sum(-1), 0)

    def test_parity_recurrences(self) -> None:
        for m in range(301):
            self.assertEqual(
                popcount_sum(2 * m),
                popcount_sum(m) + popcount_sum(m - 1) + m,
            )
            self.assertEqual(
                popcount_sum(2 * m + 1),
                2 * popcount_sum(m) + m + 1,
            )


class BinaryDefectTests(unittest.TestCase):
    def test_base_case(self) -> None:
        for b in range(100):
            self.assertEqual(binary_defect(0, b), (b + 1).bit_count())
            self.assertEqual(binary_defect(b, 0), (b + 1).bit_count())

    def test_parity_identities(self) -> None:
        for u in range(41):
            for v in range(41):
                with self.subTest(u=u, v=v):
                    self.assertEqual(
                        binary_defect(2 * u, 2 * v),
                        binary_defect(u - 1, v)
                        + binary_defect(u, v - 1)
                        + 1,
                    )
                    self.assertEqual(
                        binary_defect(2 * u, 2 * v + 1),
                        binary_defect(u, v) + binary_defect(u - 1, v),
                    )
                    self.assertEqual(
                        binary_defect(2 * u + 1, 2 * v + 1),
                        2 * binary_defect(u, v),
                    )

    def test_key_inequality(self) -> None:
        for a in range(101):
            for b in range(101):
                self.assertGreaterEqual(
                    binary_defect(a, b), min(a, b) + 1, (a, b)
                )


class RecurrenceTests(unittest.TestCase):
    def test_full_recurrence_and_balanced_maximizer(self) -> None:
        values, maximizers = compute_x_full(400)
        self.assertEqual(values, [popcount_sum(i) for i in range(401)])
        for i in range(2, 401):
            self.assertIn(balanced_index(i), maximizers[i])

    def test_balanced_maximizer_need_not_be_unique(self) -> None:
        values, maximizers = compute_x_full(4)
        self.assertEqual(values[4], 5)
        self.assertEqual(maximizers[4], [1, 2])


class PermutationTests(unittest.TestCase):
    def test_score_examples(self) -> None:
        self.assertEqual(score((1,)), 0)
        self.assertEqual(score((1, 2)), 1)
        self.assertEqual(score((2, 1, 3)), 3)
        self.assertEqual(score((2, 3, 1, 4)), 5)

    def test_exhaustive_permutations_through_nine(self) -> None:
        expected = [1, 3, 5, 8, 10, 13, 16, 20]
        actual = []
        for n in range(2, 10):
            with self.subTest(n=n):
                value = brute_force_S(n)
                self.assertEqual(value, S_closed(n))
                actual.append(value)
        self.assertEqual(actual, expected)

    def test_a330038_values_through_twelve(self) -> None:
        self.assertEqual(
            [S_closed(n) for n in range(2, 13)],
            [1, 3, 5, 8, 10, 13, 16, 20, 22, 25, 28],
        )


if __name__ == "__main__":
    unittest.main()
