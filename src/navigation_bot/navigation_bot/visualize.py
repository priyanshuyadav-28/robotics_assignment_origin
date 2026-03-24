import matplotlib.pyplot as plt
from path_smoothing import smooth_path

# Waypoints
waypoints = [(0,0), (1,2), (3,3), (5,2), (6,0)]

# Smooth path
smooth = smooth_path(waypoints)

# Plot
x = [p[0] for p in smooth]
y = [p[1] for p in smooth]

wx = [p[0] for p in waypoints]
wy = [p[1] for p in waypoints]

plt.plot(x, y, label="Smooth Path")
plt.scatter(wx, wy, color='red', label="Waypoints")

plt.legend()
plt.title("Path Smoothing Visualization")
plt.grid()
plt.show()
