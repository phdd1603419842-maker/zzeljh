import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose


def normalize_angle(angle):
    while angle > math.pi:
        angle -= 2.0 * math.pi
    while angle < -math.pi:
        angle += 2.0 * math.pi
    return angle


class SquareMover(Node):
    """基于 /turtle1/pose 位姿反馈的闭环正方形轨迹。"""

    def __init__(self):
        super().__init__('square_mover')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.subscription = self.create_subscription(
            Pose, '/turtle1/pose', self.on_pose, 10)
        self.timer = self.create_timer(0.1, self.on_timer)

        self.pose = None
        self.start = None
        self.waypoints = []
        self.index = 0
        self.phase = 'turn'      # turn: 原地转向, drive: 前进
        self.finished = False
        self.get_logger().info('square_mover (closed-loop) started')

    def on_pose(self, msg):
        self.pose = msg
        if self.start is None:
            self.start = (msg.x, msg.y)
            x, y = msg.x, msg.y
            # 以当前位置为起点，边长为 2 的正方形
            self.waypoints = [
                (x + 2.0, y),
                (x + 2.0, y + 2.0),
                (x, y + 2.0),
                (x, y),
            ]
            self.get_logger().info(
                f'start=({x:.2f}, {y:.2f}), 4 waypoints ready')

    def on_timer(self):
        if self.pose is None or self.finished:
            return

        if self.index >= len(self.waypoints):
            self.publisher.publish(Twist())
            self.finished = True
            self.get_logger().info('square finished')
            return

        target_x, target_y = self.waypoints[self.index]
        dx = target_x - self.pose.x
        dy = target_y - self.pose.y
        distance = math.hypot(dx, dy)
        heading_error = normalize_angle(
            math.atan2(dy, dx) - self.pose.theta)

        if distance < 0.08:
            self.index += 1
            self.phase = 'turn'
            self.get_logger().info(
                f'reached waypoint {self.index}/{len(self.waypoints)}')
            return

        msg = Twist()
        if self.phase == 'turn':
            if abs(heading_error) < 0.05:
                self.phase = 'drive'
            else:
                msg.angular.z = max(-1.5, min(1.5, 2.0 * heading_error))
        if self.phase == 'drive':
            msg.linear.x = min(1.0, 1.5 * distance)
            msg.angular.z = max(-1.5, min(1.5, 2.0 * heading_error))

        self.publisher.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = SquareMover()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
