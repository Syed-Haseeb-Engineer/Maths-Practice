import numpy as np
import matplotlib.pyplot as plt

# The operations

#Linearly dependend means if we multiple any constant with different vectors they will on same line
# v1 = np.array([1, 0.5])
# v2 = np.array([-1, -0.5])

#Linearly independent means if we multiple any constant with different vectors they will not on same line
v1 = np.array([1, 2])
v2 = np.array([0, 3])


print(f"Spanning space using base vectors {v1} and {v2}...")

# Generate 500 random linear combinations (c1*v1 + c2*v2)
c1 = np.random.uniform(-3, 3, 500)
c2 = np.random.uniform(-3, 3, 500)

# Multiply combinations (Multiple vectors = points)
span_points = np.outer(c1, v1) + np.outer(c2, v2)

# Visualization
plt.figure(figsize=(6, 6))
# Plot the multiple vectors as points
plt.scatter(span_points[:, 0], span_points[:, 1], color='purple', s=5, alpha=0.5, label='Span (Combinations)')
# Plot the original two base vectors as arrows
plt.quiver(0, 0, v1[0], v1[1], angles='xy', scale_units='xy', scale=1, color='blue', label='v1')
plt.quiver(0, 0, v2[0], v2[1], angles='xy', scale_units='xy', scale=1, color='red', label='v2')

plt.xlim(-4, 4)
plt.ylim(-4, 4)
plt.grid(True, linestyle='--')
plt.axhline(0, color='black', lw=1); plt.axvline(0, color='black', lw=1)
plt.legend()
plt.title("5. Span (All possible linear combinations)")
plt.show()


# #3d dependent and independent span
# import numpy as np
# import matplotlib.pyplot as plt

# # Fix seed so you can verify numbers manually
# rng = np.random.default_rng(42)

# # Base 2D sheet vectors (both are in 3D space)
# v1 = np.array([1.0, 0.0, 0.2])
# v2 = np.array([0.0, 1.0, 0.4])

# # Case 1: Independent v3 (points OUT of the v1-v2 sheet)
# v3_indep = np.array([0.3, 0.2, 1.5])

# # Case 2: Dependent v3 (exact combination of v1 and v2 -> stuck in the sheet)
# v3_dep = 0.5 * v1 + 0.5 * v2

# # Print ranks so you can verify mathematically
# M_indep = np.column_stack([v1, v2, v3_indep])
# M_dep = np.column_stack([v1, v2, v3_dep])
# print("Independent matrix rank:", np.linalg.matrix_rank(M_indep), "| det:", round(np.linalg.det(M_indep), 4))
# print("Dependent matrix rank:  ", np.linalg.matrix_rank(M_dep),   "| det:", round(np.linalg.det(M_dep), 4))

# # Generate 300 random (c1, c2) pairs to form one flat 2D sheet
# c1 = rng.uniform(-2, 2, 300)
# c2 = rng.uniform(-2, 2, 300)
# base_sheet = np.outer(c1, v1) + np.outer(c2, v2)

# # Manual check on the very first point (index 0)
# print(f"\nManual check for point 0:")
# print(f"c1={c1[0]:.2f}, c2={c2[0]:.2f} -> base_sheet[0] = {np.round(base_sheet[0], 3)}")

# # Fix 3 distinct slices of c3 so you can visually see the sheet move
# c3_slices = [-2.0, 0.0, 2.0]
# slice_colors = ["tab:orange", "tab:purple", "tab:green"]

# fig = plt.figure(figsize=(13, 6))

# # --- Left plot: Independent v3 (sheet lifts into 3D space) ---
# ax1 = fig.add_subplot(121, projection="3d")
# for c3, color in zip(c3_slices, slice_colors):
#     shifted_sheet = base_sheet + c3 * v3_indep
#     ax1.scatter(
#         shifted_sheet[:, 0], shifted_sheet[:, 1], shifted_sheet[:, 2],
#         s=8, alpha=0.55, color=color, label=f"Sheet at c3={c3}"
#     )

# ax1.quiver(0, 0, 0, *v1, color="blue", linewidth=2.5, label="v1")
# ax1.quiver(0, 0, 0, *v2, color="red", linewidth=2.5, label="v2")
# ax1.quiver(0, 0, 0, *v3_indep, color="black", linewidth=2.5, label="v3 (indep)")
# ax1.set_title("Independent v3 (Rank 3): Sheets Stack in 3D")
# ax1.set_xlabel("X"); ax1.set_ylabel("Y"); ax1.set_zlabel("Z")
# ax1.legend(fontsize=8)

# # --- Right plot: Dependent v3 (all sheets stay trapped on ONE plane) ---
# ax2 = fig.add_subplot(122, projection="3d")
# for c3, color in zip(c3_slices, slice_colors):
#     shifted_sheet = base_sheet + c3 * v3_dep
#     ax2.scatter(
#         shifted_sheet[:, 0], shifted_sheet[:, 1], shifted_sheet[:, 2],
#         s=8, alpha=0.55, color=color, label=f"Sheet at c3={c3}"
#     )

# ax2.quiver(0, 0, 0, *v1, color="blue", linewidth=2.5, label="v1")
# ax2.quiver(0, 0, 0, *v2, color="red", linewidth=2.5, label="v2")
# ax2.quiver(0, 0, 0, *v3_dep, color="black", linewidth=2.5, label="v3 (dep)")
# ax2.set_title("Dependent v3 (Rank 2): Stuck on One 2D Sheet")
# ax2.set_xlabel("X"); ax2.set_ylabel("Y"); ax2.set_zlabel("Z")
# ax2.legend(fontsize=8)

# plt.tight_layout()
# plt.show()




#3D Span & Basis Verification (Plane vs. Full 3D Volume)

# import numpy as np
# import matplotlib.pyplot as plt

# rng = np.random.default_rng(42)

# # Case A: Two independent vectors in 3D -> span is a 2D plane through the origin
# v1 = np.array([1.0, 0.5, 0.2])
# v2 = np.array([-0.4, 1.2, 0.8])
# basis_3d = np.column_stack([v1, v2])  # shape (3, 2)

# # Case B: Uncomment below to test 3 independent vectors -> span fills 3D space
# # v3 = np.array([0.5, -0.7, 1.5])
# # basis_3d = np.column_stack([v1, v2, v3])

# n_samples = 600
# coeffs = rng.uniform(-2.5, 2.5, size=(n_samples, basis_3d.shape[1]))
# span_points_3d = coeffs @ basis_3d.T  # shape (n_samples, 3)

# rank = np.linalg.matrix_rank(basis_3d)
# print(f"3D basis shape: {basis_3d.shape} | Rank: {rank} | Independent: {rank == basis_3d.shape[1]}")

# fig = plt.figure(figsize=(7, 6))
# ax = fig.add_subplot(111, projection="3d")

# ax.scatter(
#     span_points_3d[:, 0],
#     span_points_3d[:, 1],
#     span_points_3d[:, 2],
#     s=8,
#     alpha=0.35,
#     color="purple",
#     label="Span combinations",
# )

# colors = ["blue", "red", "green"]
# for i in range(basis_3d.shape[1]):
#     vec = basis_3d[:, i]
#     ax.quiver(0, 0, 0, vec[0], vec[1], vec[2], color=colors[i], linewidth=2.5, label=f"v{i+1}")

# ax.set_xlabel("x")
# ax.set_ylabel("y")
# ax.set_zlabel("z")
# ax.set_title(f"3D Span Verification (rank={rank} of {basis_3d.shape[1]} vectors)")
# ax.legend()
# plt.tight_layout()
# plt.show()



# Dimension-Agnostic Verification (1D, 2D, 3D, 5D, 50D+)
# import numpy as np


# def verify_span_and_independence(basis_vectors: np.ndarray, test_vector: np.ndarray | None = None, tol: float = 1e-10):
#     """
#     basis_vectors: shape (dim, k) where each column is a vector in R^dim.
#     test_vector: optional shape (dim,) vector to test membership in span(basis_vectors).
#     """
#     dim, k = basis_vectors.shape
#     s = np.linalg.svd(basis_vectors, compute_uv=False)
#     rank = int(np.sum(s > tol))
#     is_independent = rank == k

#     # Orthonormal basis for column space via SVD
#     u, _, _ = np.linalg.svd(basis_vectors, full_matrices=False)
#     q = u[:, :rank]

#     print(f"Dimension: {dim}D | Vectors: {k} | Numerical rank: {rank}")
#     print(f"Linearly independent: {is_independent}")
#     print(f"Singular values: {np.round(s, 4)}")

#     if test_vector is not None:
#         # Project test_vector onto span(basis_vectors); residual ~ 0 means it is in the span
#         proj = q @ (q.T @ test_vector)
#         residual_norm = float(np.linalg.norm(test_vector - proj))
#         in_span = residual_norm <= 1e-7
#         print(f"Test vector in span: {in_span} (residual norm = {residual_norm:.2e})")


# # Example 1: 4D space with 3 independent vectors
# B_4d = np.array([
#     [1.0, 0.0, 2.0],
#     [0.0, 1.0, -1.0],
#     [1.0, 1.0, 0.0],
#     [0.0, 2.0, 1.0],
# ])
# u_in_span = B_4d @ np.array([1.5, -0.5, 2.0])
# u_outside = np.array([0.0, 0.0, 0.0, 1.0])

# print("--- 4D Independent Check ---")
# verify_span_and_independence(B_4d, u_in_span)
# print("--- 4D Outside-Span Check ---")
# verify_span_and_independence(B_4d, u_outside)

# # Example 2: 5D space with a redundant (linearly dependent) 3rd vector
# B_5d_dep = np.column_stack([
#     np.array([2.0, 1.0, 0.0, -1.0, 3.0]),
#     np.array([0.0, 1.0, 1.0, 2.0, -1.0]),
#     2.0 * np.array([2.0, 1.0, 0.0, -1.0, 3.0]) - np.array([0.0, 1.0, 1.0, 2.0, -1.0]),
# ])
# print("--- 5D Dependent Check ---")
# verify_span_and_independence(B_5d_dep)



# import numpy as np


# def check_reachability(vectors: np.ndarray, target: np.ndarray, tol: float = 1e-10):
#     """
#     vectors: shape (n, k) where each column is a vector in R^n.
#     target:  shape (n,) vector b in R^n.
#     """
#     n, k = vectors.shape
#     rank_v = int(np.linalg.matrix_rank(vectors, tol=tol))
#     augmented = np.column_stack([vectors, target])
#     rank_aug = int(np.linalg.matrix_rank(augmented, tol=tol))

#     # Least-squares coefficients c* minimizing ||V c - b||_2
#     coeffs, residuals, rank_svd, s = np.linalg.lstsq(vectors, target, rcond=None)
#     residual_norm = float(np.linalg.norm(vectors @ coeffs - target))

#     spans_all_rn = (k >= n) and (rank_v == n)
#     target_reachable = (rank_aug == rank_v) and (residual_norm <= 1e-7)

#     print(f"Space: R^{n} | Vectors given: {k} | rank(V) = {rank_v} | rank([V|b]) = {rank_aug}")
#     print(f"Spans all of R^{n}: {spans_all_rn}")
#     print(f"Target b reachable: {target_reachable} | residual ||V c* - b||_2 = {residual_norm:.2e}")

#     if n == k:
#         det_v = float(np.linalg.det(vectors))
#         print(f"Square check: det(V) = {det_v:.4e} | invertible = {rank_v == n}")

#     if target_reachable:
#         print(f"Coefficients c* (first 6): {np.round(coeffs[:6], 4)}")
#     return target_reachable, coeffs


# # Example 1: 4 vectors in R^4 (full rank -> spans all of R^4)
# V_full = np.array([
#     [1.0, 0.0, 2.0, 1.0],
#     [0.0, 1.0, -1.0, 3.0],
#     [1.0, 1.0, 0.0, 2.0],
#     [0.0, 2.0, 1.0, -1.0],
# ])
# b_any = np.array([5.0, -2.0, 4.0, 1.0])
# print("--- Case 1: n=4 full rank ---")
# check_reachability(V_full, b_any)

# # Example 2: 4 vectors in R^4 with rank 2 (v3 = v1+v2, v4 = 2*v1)
# v1, v2 = V_full[:, 0], V_full[:, 1]
# V_rank2 = np.column_stack([v1, v2, v1 + v2, 2.0 * v1])
# b_in_span = 3.0 * v1 - 1.5 * v2
# b_outside = np.array([0.0, 0.0, 0.0, 1.0])

# print("--- Case 2: rank-deficient, target IN span ---")
# check_reachability(V_rank2, b_in_span)

# print("--- Case 3: rank-deficient, target OUTSIDE span ---")
# check_reachability(V_rank2, b_outside)