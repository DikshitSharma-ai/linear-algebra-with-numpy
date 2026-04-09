# ============================================
# LINEAR ALGEBRA WITH NUMPY
# Author: Dikshit Sharma
# ============================================

# This project demonstrates:
# - Vector operations (Dot Product)
# - Matrix transformation
# - Determinant & Inverse
# - Eigenvalues & Eigenvectors
# - Column Space (basic idea)
# - Null Space (basic check)

import numpy as np


# ============================================
# VECTOR OPERATIONS (DOT PRODUCT)
# ============================================
print("----- VECTOR & DOT PRODUCT -----")

v1 = np.array([1, 2])
v2 = np.array([3, 4])

dot_product = np.dot(v1, v2)

print("Vector 1:", v1)
print("Vector 2:", v2)
print("Dot Product:", dot_product)


# ============================================
# MATRIX TRANSFORMATION
# ============================================
print("\n----- MATRIX & TRANSFORMATION -----")

A = np.array([
    [2, 1],
    [1, 1]
])

v = np.array([3, 4])

transformation = A @ v

print("Matrix A:\n", A)
print("Vector v:", v)
print("Transformation (A @ v):", transformation)


# ============================================
# DETERMINANT & INVERSE
# ============================================
print("\n----- DETERMINANT & INVERSE -----")

det = np.linalg.det(A)
inv = np.linalg.inv(A)

print("Determinant:", det)
print("Inverse:\n", inv)

# Check Identity Matrix
identity_check = A @ inv
print("Check Identity (A @ A_inv):\n", identity_check)


# ============================================
# EIGEN VALUES & VECTORS
# ============================================
print("\n----- EIGEN VALUES & VECTORS -----")

values, vectors = np.linalg.eig(A)

print("Eigenvalues:", values)
print("Eigenvectors:\n", vectors)


# ============================================
# COLUMN SPACE (BASIC IDEA)
# ============================================
print("\n----- COLUMN SPACE (BASIC IDEA) -----")

print("Columns of A span the space:")
print("Column 1:", A[:, 0])
print("Column 2:", A[:, 1])


# ============================================
# NULL SPACE (SIMPLE CHECK)
# ============================================
print("\n----- NULL SPACE (SIMPLE CHECK) -----")

B = np.array([
    [1, 2],
    [2, 4]
])

test_v = np.array([2, -1])

result = B @ test_v

print("Matrix B:\n", B)
print("Test Vector:", test_v)
print("B @ v:", result)

print("\nIf result is [0, 0], vector belongs to null space ")