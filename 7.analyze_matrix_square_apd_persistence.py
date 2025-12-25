import itertools
import numpy as np

# =============================
# Basic Configurations
# =============================
n = 4
perms = list(itertools.permutations(range(n)))

def sign_of_perm(p):
    inv = 0
    for i in range(len(p)):
        for j in range(i+1, len(p)):
            if p[i] > p[j]:
                inv += 1
    return -1 if inv % 2 else 1

def perm_matrix(p):
    P = np.zeros((n, n), dtype=int)
    for i, j in enumerate(p):
        P[i, j] = 1
    return P

# Precomputing parity and permutation matrices
perm_data = [(p, sign_of_perm(p), perm_matrix(p)) for p in perms]

def calculate_apd_upto4(A):
    """Calculates APD for degrees 1 to 4 using Python integers to avoid overflow."""
    apd = {m: 0 for m in range(1, 5)}
    for _, sgn, P in perm_data:
        # trace calculation
        val = int(np.trace(A @ P))
        for m in range(1, 5):
            apd[m] += sgn * (val ** m)
    return apd

def get_m1(apd):
    """Returns the first appearance degree m1."""
    for m in range(1, 5):
        if apd[m] != 0:
            return m
    return float("inf")

# =============================
# G51: Complete Alternating Magic Squares
# =============================
magic_squares = {
    "No.2": np.array([[1, 2, 15, 16], [13, 14, 3, 4], [12, 7, 10, 5], [8, 11, 6, 9]]),
    "No.87": np.array([[1, 7, 14, 12], [9, 15, 4, 6], [8, 2, 13, 11], [16, 10, 3, 5]]),
    "No.100": np.array([[1, 8, 9, 16], [14, 13, 4, 3], [7, 2, 15, 10], [12, 11, 6, 5]]),
    "No.179": np.array([[1, 12, 13, 8], [15, 10, 3, 6], [2, 7, 14, 11], [16, 5, 4, 9]]),
    "No.211": np.array([[2, 1, 16, 15], [14, 13, 4, 3], [11, 8, 9, 6], [7, 12, 5, 10]]),
    "No.285": np.array([[2, 7, 10, 15], [11, 12, 5, 6], [8, 1, 16, 9], [13, 14, 3, 4]]),
    "No.318": np.array([[2, 8, 11, 13], [10, 16, 5, 3], [7, 1, 12, 14], [15, 9, 6, 4]]),
    "No.376": np.array([[2, 11, 14, 7], [16, 9, 4, 5], [1, 8, 13, 12], [15, 6, 3, 10]]),
    "No.448": np.array([[3, 4, 13, 14], [15, 16, 1, 2], [6, 9, 8, 11], [10, 5, 12, 7]]),
    "No.482": np.array([[3, 6, 15, 10], [13, 8, 1, 12], [4, 9, 16, 5], [14, 11, 2, 7]]),
    "No.617": np.array([[4, 3, 14, 13], [15, 10, 7, 2], [6, 5, 12, 11], [9, 16, 1, 8]]),
    "No.619": np.array([[4, 3, 14, 13], [16, 15, 2, 1], [5, 10, 7, 12], [9, 6, 11, 8]]),
    "No.645": np.array([[4, 5, 16, 9], [14, 7, 2, 11], [3, 10, 15, 6], [13, 12, 1, 8]]),
    "No.665": np.array([[4, 6, 15, 9], [14, 12, 7, 1], [3, 5, 10, 16], [13, 11, 2, 8]]),
    "No.777": np.array([[5, 3, 16, 10], [11, 13, 8, 2], [6, 4, 9, 15], [12, 14, 1, 7]]),
    "No.793": np.array([[5, 6, 11, 12], [16, 9, 8, 1], [3, 4, 13, 14], [10, 15, 2, 7]])
}

print("="*60)
print("ANALYSIS: APD PERSISTENCE IN MATRIX SQUARES (A * A)")
print("="*60)
print("Testing if G51 (m1=inf) maintains high symmetry after squaring.\n")

for name, A in magic_squares.items():
    B = A @ A  # Squared Matrix
    apd = calculate_apd_upto4(B)
    m1_B = get_m1(apd)

    print(f"{name} (Original m1 = inf):")
    print(f"  A^2 Resulting m1 = {m1_B}")
    for m in range(1, 5):
        print(f"    APD_{m} = {apd[m]}")
    print("-" * 40)