# DP Image Compare (Unit 4 Individual Project)

Compares two black-and-white images row by row using dynamic programming.
X is `I x J` and Y is `I x K`. Each pixel is `0` (black) or `1` (white).

## Files

- `image_compare.py`: the algorithm, the assignment's example with every D
  matrix printed, and timing tests.
- `CS627_Unit4_IP_Image_Compare.docx`: the paper (portfolio of Units 1–3
  plus the Unit 4 design, optimality and complexity analysis).
- `test_image_compare.py`: unit tests, including a check of every D entry
  against a plain recursive definition.

## Algorithm

For each row `i`, fill a `(J+1) x (K+1)` distance matrix:

```
D[0][0] = 0,  D[j][0] = j,  D[0][k] = k
D[j][k] = min( D[j-1][k-1] + (X[i][j] != Y[i][k]),   change / match
               D[j-1][k]   + 1,                       X pixel not in Y
               D[j][k-1]   + 1 )                      Y pixel not in X
```

- `minVal_i` = smallest number in the bottom row of D
- `totalDifference` = sum of `minVal_i`
- if `totalDifference > thresh`, the images are different; otherwise they are similar

Time `Θ(I·J·K)`, which is `Θ(n³)` for `n x n` images. Space `Θ(J·K)`, or `Θ(K)` if only two rows of D are kept.

## Run

```bash
python3 image_compare.py
python3 -m unittest
```
