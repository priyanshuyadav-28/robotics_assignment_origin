import numpy as np
from scipy.interpolate import CubicSpline

def smooth_path(waypoints, num_points=100):
    waypoints = np.array(waypoints)
    t = np.arange(len(waypoints))

    cs_x = CubicSpline(t, waypoints[:, 0])
    cs_y = CubicSpline(t, waypoints[:, 1])

    t_new = np.linspace(0, len(waypoints) - 1, num_points)

    x_smooth = cs_x(t_new)
    y_smooth = cs_y(t_new)

    return list(zip(x_smooth, y_smooth))
