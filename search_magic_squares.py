"""
Brute-force search for a 3x3 magic square whose entries are perfect squares.
We look for distinct positive integer squares a^2,...,i^2 arranged so each row/col/diag sums to same M.
Property: center = e^2, magic sum M = 3*e^2, and opposite pairs must sum to 2*e^2.

Search parameters can be tuned by MAX_E.
"""
from itertools import combinations, product
import math

def find_magic_square(max_e=200, require_distinct=True):
    for e in range(1, max_e+1):
        center = e*e
        M = 3*center
        target = 2*center
        # candidate squares that could appear (must be <= M because any row sum is M)
        max_val = int(math.isqrt(M))
        squares = [i*i for i in range(0, max_val+1)]  # include 0^2 optionally
        # build mapping from square value to base integer
        val_to_n = {i*i: i for i in range(0, max_val+1)}
        # find pairs of squares summing to target
        pairs = []
        val_set = set(squares)
        for a in squares:
            b = target - a
            if b in val_set:
                # keep ordered with a<=b to avoid duplicates
                if a <= b:
                    pairs.append((a,b))
        if len(pairs) < 4:
            continue
        # We need four opposite pairs (a,i),(b,h),(c,g),(d,f)
        # Iterate combinations of 4 distinct pairs
        for chosen in combinations(pairs, 4):
            # collect all numbers used
            nums = [x for p in chosen for x in p]
            # if require distinct, enforce all nine (including center) distinct
            if require_distinct:
                if len(set(nums + [center])) != 9:
                    continue
            # Now try assignments of these 4 pairs to positions
            # pairs order corresponds to (a,i),(b,h),(c,g),(d,f)
            for perm in product(*[[(p[0],p[1]),(p[1],p[0])] for p in chosen]):
                a,i = perm[0]
                b,h = perm[1]
                c,g = perm[2]
                d,f = perm[3]
                # build square
                A = [[a,b,c],[d,center,f],[g,h,i]]
                # check all row sums
                rows_ok = all(sum(row)==M for row in A)
                cols_ok = all(sum(A[r][c] for r in range(3))==M for c in range(3))
                diag_ok = (A[0][0]+A[1][1]+A[2][2]==M) and (A[0][2]+A[1][1]+A[2][0]==M)
                if rows_ok and cols_ok and diag_ok:
                    # Found one
                    def n(x):
                        return val_to_n.get(x, int(math.isqrt(x)))
                    print(f"Found magic square with center e={e} (e^2={center}), M={M}:")
                    for row in A:
                        print([f"{n(v)}^2={v}" for v in row])
                    return A, e
    return None, None

if __name__ == '__main__':
    A,e = find_magic_square(max_e=500, require_distinct=True)
    if A is None:
        print('No 3x3 magic square of distinct perfect squares found with e up to 500.')
    else:
        print('Solution found.')
