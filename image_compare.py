"""
Unit 4 Individual Project - Comparing two black-and-white images with
dynamic programming.

Images are 2-D int arrays of 0 (black) and 1 (white):
    X is I x J  (initialImage),   Y is I x K  (finalImage).

Row i of X is compared with row i of Y by filling a distance matrix D of
size (J+1) x (K+1) with the recurrence from the assignment:

    D[j][k] = min( D[j-1][k-1] + (0 if X[i][j] == Y[i][k] else 1),   Line 1
                   D[j-1][k]   + 1,   X[i][j] not in Y's row          Line 2
                   D[j][k-1]   + 1 )  Y[i][k] not in X's row          Line 3

with base cases D[0][0] = 0, D[j][0] = j, D[0][k] = k.

The row difference is the number of single-pixel edits (change, delete,
insert) needed to turn one row into the other. minVal_i is the smallest
entry in the bottom row of D, totalDifference = sum of minVal_i, and the
images are "different" when totalDifference > thresh.
"""


def distance_matrix(x_row, y_row):
    """Fill and return the (J+1) x (K+1) D matrix for one pair of rows. O(J*K)."""
    J, K = len(x_row), len(y_row)
    D = [[0] * (K + 1) for _ in range(J + 1)]
    for j in range(J + 1):
        D[j][0] = j                    # delete j pixels of X to reach an empty row
    for k in range(K + 1):
        D[0][k] = k                    # insert k pixels of Y into an empty row
    for j in range(1, J + 1):
        for k in range(1, K + 1):
            cost = 0 if x_row[j - 1] == y_row[k - 1] else 1
            D[j][k] = min(D[j - 1][k - 1] + cost,   # Line 1: match / change
                          D[j - 1][k] + 1,          # Line 2: X pixel not in Y
                          D[j][k - 1] + 1)          # Line 3: Y pixel not in X
    return D


def row_difference(x_row, y_row):
    """minVal_i: the smallest number in the bottom row of D."""
    return min(distance_matrix(x_row, y_row)[-1])


def validate(X, Y):
    if len(X) != len(Y):
        raise ValueError("X and Y must have the same number of rows (I)")
    for name, img in (("X", X), ("Y", Y)):
        width = len(img[0]) if img else 0
        for row in img:
            if len(row) != width:
                raise ValueError(f"{name} rows must all be the same length")
            if any(p not in (0, 1) for p in row):
                raise ValueError(f"{name} may contain only 0 and 1")


def compare_images(X, Y, thresh):
    """Return (declaration, totalDifference, [minVal_1 .. minVal_I])."""
    validate(X, Y)
    min_vals = [row_difference(X[i], Y[i]) for i in range(len(X))]
    total_difference = sum(min_vals)
    if total_difference > thresh:
        return "The images are different", total_difference, min_vals
    return "The images are similar", total_difference, min_vals


def print_matrix(D, x_row, y_row):
    print("        " + "  ".join(f"{p}" for p in ["-"] + list(y_row)))
    for j, line in enumerate(D):
        label = "-" if j == 0 else str(x_row[j - 1])
        print(f"     {label}  " + "  ".join(str(v) for v in line))


# The example images from the assignment.
EXAMPLE_X = [[0, 0, 1, 1, 0],
             [1, 1, 0, 0, 1],
             [0, 0, 1, 1, 1]]
EXAMPLE_Y = [[0, 0, 1, 1, 0],
             [0, 1, 0, 0, 1],
             [1, 0, 1, 1, 1]]


if __name__ == "__main__":
    import random
    import time

    print("Example from the assignment (thresh = 2)")
    for i, (xr, yr) in enumerate(zip(EXAMPLE_X, EXAMPLE_Y), start=1):
        D = distance_matrix(xr, yr)
        print(f"  Row {i}: X = {''.join(map(str, xr))}  Y = {''.join(map(str, yr))}")
        print_matrix(D, xr, yr)
        print(f"     minVal_{i} = {min(D[-1])}\n")
    for thresh in (2, 1):
        verdict, total, vals = compare_images(EXAMPLE_X, EXAMPLE_Y, thresh)
        print(f"  thresh = {thresh}: totalDifference = {total} -> {verdict}")

    print("\nDifferent widths (I = 2, J = 6, K = 4, thresh = 3)")
    X = [[1, 0, 1, 1, 0, 0], [0, 0, 0, 1, 1, 1]]
    Y = [[1, 0, 1, 1], [0, 1, 1, 1]]
    print("  ", compare_images(X, Y, 3))

    print("\nRunning time growth (random images, I x J vs I x K)")
    random.seed(4)
    for I, J, K in ((50, 50, 50), (100, 50, 50), (50, 100, 50),
                    (50, 50, 100), (100, 100, 100), (200, 200, 200)):
        X = [[random.randint(0, 1) for _ in range(J)] for _ in range(I)]
        Y = [[random.randint(0, 1) for _ in range(K)] for _ in range(I)]
        t0 = time.perf_counter()
        compare_images(X, Y, 0)
        ms = (time.perf_counter() - t0) * 1e3
        print(f"  I={I:3d} J={J:3d} K={K:3d}  I*J*K={I*J*K:>9,}  {ms:8.1f} ms"
              f"  ({ms * 1e6 / (I*J*K):.0f} ns per cell)")
