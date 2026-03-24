#  ROS2 Navigation Assignment

##  Overview
This project implements a complete navigation pipeline for a differential drive robot using ROS2. The system takes discrete waypoints, generates a smooth trajectory, and enables the robot to follow it using a trajectory tracking controller.

---

##  Problem Context
The construction industry has seen declining productivity despite advancements in technology. Autonomous robotics offers a scalable solution to improve efficiency.

This project focuses on robot navigation, a critical component in enabling autonomous robots to operate effectively in real-world environments.

---

##  System Architecture
Waypoints → Path Smoothing → Trajectory Generation → Controller → Robot Motion

---

##  Features
### Path Smoothing
- Implemented using Cubic Spline interpolation  
- Converts discrete waypoints into a smooth continuous path  

### Trajectory Generation
- Generates time-parameterized trajectory `(x, y, t)`  
- Uses constant velocity model  

### Trajectory Tracking Controller
- Lookahead-based controller (Pure Pursuit inspired)  
- Computes velocity commands `(v, ω)`  
- Ensures smooth path following  

## Visualization
- Path visualization using RViz  
- Real-time robot movement in simulation  

---

 Technologies Used
- ROS2 (Humble)
- Python
- RViz
- Gazebo (optional)

---

## How to Run

### 1. Build Workspace
cd ~/robotics_assig
colcon build
source install/setup.bash

### 2. Run Node
ros2 run navigation_bot nav_node

### 3. Open RViz
rviz2


- Add → Path → Topic `/path`
- Set Fixed Frame → `odom`


##  Demo Video
Add your video link here


## Design Choices

- **Cubic Splines** chosen for smooth and continuous path generation  
- **Constant velocity model** for simple trajectory generation  
- **Pure Pursuit controller** for stable and efficient tracking  

---

## Future Improvements

- Obstacle avoidance using costmaps  
- Dynamic trajectory replanning  
- Model Predictive Control (MPC)  
- Real robot deployment  

---

## AI Tools Used
- ChatGPT for debugging and architecture guidance  

---

## Conclusion
This project demonstrates a complete navigation pipeline including path smoothing, trajectory generation, and tracking, which are essential for autonomous robotic systems.

---
