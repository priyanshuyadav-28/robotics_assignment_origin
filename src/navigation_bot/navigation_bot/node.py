import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist, PoseStamped
from nav_msgs.msg import Path
import time
from navigation_bot.path_smoothing import smooth_path
from navigation_bot.trajectory import generate_trajectory

class NavigationNode(Node):

    def __init__(self):
        super().__init__('navigation_node')

        
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 20)

        # ✅ Publisher for path visualization
        self.path_publisher = self.create_publisher(Path, '/path', 10)

        self.timer = self.create_timer(0.1, self.control_loop)

        # Waypoints
        self.waypoints = [(0,0), (0,4), (4,4), (4,0), (4,0)]

        # Smooth path
        self.smooth_path = smooth_path(self.waypoints)

        self.get_logger().info(f"Generated {len(self.smooth_path)} smooth points")

        
        self.publish_path()

   
    def publish_path(self):
        path_msg = Path()
        path_msg.header.frame_id = "odom"

        for point in self.smooth_path:
            pose = PoseStamped()
            pose.pose.position.x = point[0]
            pose.pose.position.y = point[1]
            pose.pose.orientation.w = 1.0
            path_msg.poses.append(pose)

        self.path_publisher.publish(path_msg)

    def control_loop(self):
        self.publish_path()
        msg = Twist()
        msg.linear.x = 0.2
        msg.angular.z = 0.0
        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = NavigationNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
