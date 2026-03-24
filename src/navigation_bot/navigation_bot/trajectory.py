import numpy as np

def generate_trajectory(path, velocity=0.5):
    trajectory = []
    time = 0.0

    for i in range(len(path)):
        if i > 0:
            dx = path[i][0] - path[i-1][0]
            dy = path[i][1] - path[i-1][1]
            dist = np.sqrt(dx**2 + dy**2)

            dt = dist / velocity
            time += dt

        trajectory.append((path[i][0], path[i][1], time))
        def trajectory_tracking(self):
    current_time = time.time() - self.start_time

    target = None

    for point in self.trajectory:
        x, y, t = point
        if t >= current_time:
            target = (x, y)
            break

    if target is None:
        return 0.0, 0.0

    dx = target[0] - self.robot_x
    dy = target[1] - self.robot_y

    distance = (dx**2 + dy**2) ** 0.5

    angle_to_target = math.atan2(dy, dx)
    alpha = angle_to_target - self.robot_theta

    # control
    v = min(0.5, distance)   # slow near goal
    omega = 2 * math.sin(alpha)

    return v, omega

    return trajectory
