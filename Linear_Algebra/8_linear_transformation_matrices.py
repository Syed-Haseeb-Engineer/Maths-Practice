# import numpy as np
# import matplotlib.pyplot as plt

# # Generate a grid of points
# x, y = np.meshgrid(np.arange(-3, 4, 1), np.arange(-3, 4, 1))
# grid_points = np.vstack([x.flatten(), y.flatten()])

# # Define a transformation matrix (a slight stretch and tilt)
# M = np.array([[1.5, 0.5], 
#               [0.2, 1.2]])

# # Apply transformation
# transformed_grid = np.dot(M, grid_points)

# fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))

# # Original Grid
# ax1.scatter(grid_points[0], grid_points[1], color='blue', s=10)
# ax1.plot(0, 0, 'ro', markersize=8) # Mark the Origin
# ax1.set_title("Original Grid (Origin is Red)")
# ax1.grid(True); ax1.set_xlim(-6, 6); ax1.set_ylim(-6, 6)
# ax1.axhline(0, color='black'); ax1.axvline(0, color='black')

# # Transformed Grid
# ax2.scatter(transformed_grid[0], transformed_grid[1], color='purple', s=10)
# ax2.plot(0, 0, 'ro', markersize=8) # Origin stays in place!
# ax2.set_title("Transformed (Lines Parallel, Origin Fixed)")
# ax2.grid(True); ax2.set_xlim(-6, 6); ax2.set_ylim(-6, 6)
# ax2.axhline(0, color='black'); ax2.axvline(0, color='black')

# plt.show()




#3d transformation

# import numpy as np
# import matplotlib.pyplot as plt

# # 1. Generate a 3D grid of points (kept modest so CPU plotting stays snappy)
# coords = np.arange(-2, 3, 1)  # -2, -1, 0, 1, 2 -> 125 points
# X, Y, Z = np.meshgrid(coords, coords, coords)
# grid_3d = np.vstack([X.ravel(), Y.ravel(), Z.ravel()])  # shape (3, 125)

# # 2. Define 3D transformation matrices (columns = where e1, e2, e3 land)
# M_indep = np.array([
#     [1.3, 0.4, -0.2],
#     [0.2, 1.1, 0.3],
#     [-0.1, 0.2, 1.4],
# ])

# # Rank 2 (dependent): 3rd column = col1 + col2 -> collapses 3D cube onto a 2D plane
# M_dep_plane = np.column_stack([
#     [1.0, 0.2, 0.0],
#     [0.0, 1.0, 0.4],
#     [1.0, 1.2, 0.4],
# ])

# # Rank 1 (dependent): all columns are multiples of [1, 0.5, -0.5] -> collapses to a 1D line
# base_dir = np.array([1.0, 0.5, -0.5])
# M_dep_line = np.column_stack([base_dir, 2.0 * base_dir, -1.5 * base_dir])

# cases = [
#     ("Original 3D Grid", np.eye(3), "tab:blue"),
#     ("Independent (Rank 3, det != 0)", M_indep, "tab:purple"),
#     ("Dependent -> Plane (Rank 2, det = 0)", M_dep_plane, "tab:orange"),
#     ("Dependent -> Line (Rank 1, det = 0)", M_dep_line, "tab:red"),
# ]

# fig = plt.figure(figsize=(14, 10))

# for idx, (title, M, color) in enumerate(cases, start=1):
#     T = M @ grid_3d
#     rank = np.linalg.matrix_rank(M)
#     det = np.linalg.det(M)
#     print(f"{title:36s} | rank={rank} | det={det: .4f}")

#     ax = fig.add_subplot(2, 2, idx, projection="3d")
#     ax.scatter(T[0], T[1], T[2], s=14, alpha=0.65, color=color, label="Grid points")
#     ax.scatter([0], [0], [0], s=60, color="black", label="Origin (fixed)")

#     # Plot transformed basis vectors (columns of M)
#     basis_colors = ["crimson", "seagreen", "navy"]
#     for c_i in range(3):
#         v = M[:, c_i]
#         ax.quiver(0, 0, 0, v[0], v[1], v[2], color=basis_colors[c_i], linewidth=2.2)

#     lim = 4.5
#     ax.set_xlim(-lim, lim)
#     ax.set_ylim(-lim, lim)
#     ax.set_zlim(-lim, lim)
#     ax.set_xlabel("X")
#     ax.set_ylabel("Y")
#     ax.set_zlabel("Z")
#     ax.set_title(f"{title}\nrank={rank}, det={det:.2f}")
#     ax.legend(loc="upper left", fontsize=7)

# plt.tight_layout()
# plt.show()