import random
import unittest
from functools import lru_cache

from image_compare import (EXAMPLE_X, EXAMPLE_Y, compare_images,
                           distance_matrix, row_difference)


def edit_distance_recursive(a, b):
    """Plain recursive edit distance (no table) used to check the DP."""
    @lru_cache(maxsize=None)
    def d(j, k):
        if j == 0:
            return k
        if k == 0:
            return j
        return min(d(j - 1, k - 1) + (a[j - 1] != b[k - 1]),
                   d(j - 1, k) + 1, d(j, k - 1) + 1)
    return d


class TestImageCompare(unittest.TestCase):
    def test_identical_rows(self):
        self.assertEqual(row_difference([0, 0, 1, 1, 0], [0, 0, 1, 1, 0]), 0)

    def test_assignment_example(self):
        verdict, total, vals = compare_images(EXAMPLE_X, EXAMPLE_Y, 2)
        self.assertEqual(vals, [0, 1, 1])
        self.assertEqual(total, 2)
        self.assertEqual(verdict, "The images are similar")
        self.assertEqual(compare_images(EXAMPLE_X, EXAMPLE_Y, 1)[0],
                         "The images are different")

    def test_base_cases(self):
        D = distance_matrix([1, 0, 1], [0, 1])
        self.assertEqual([D[j][0] for j in range(4)], [0, 1, 2, 3])
        self.assertEqual(D[0], [0, 1, 2])

    def test_matches_recursive_definition(self):
        random.seed(1)
        for _ in range(300):
            a = tuple(random.randint(0, 1) for _ in range(random.randint(0, 8)))
            b = tuple(random.randint(0, 1) for _ in range(random.randint(0, 8)))
            D = distance_matrix(a, b)
            d = edit_distance_recursive(a, b)
            for j in range(len(a) + 1):
                for k in range(len(b) + 1):
                    self.assertEqual(D[j][k], d(j, k))

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            compare_images([[0, 1]], [[0, 1], [1, 0]], 0)   # different I
        with self.assertRaises(ValueError):
            compare_images([[0, 2]], [[0, 1]], 0)           # not black/white


if __name__ == "__main__":
    unittest.main()
