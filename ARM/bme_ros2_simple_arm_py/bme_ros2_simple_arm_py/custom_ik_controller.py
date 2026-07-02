#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from trajectory_msgs.msg import JointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint

from builtin_interfaces.msg import Duration


class CustomIKController(Node):

    def __init__(self):
        super().__init__('custom_ik_controller')

        self.publisher = self.create_publisher(
            JointTrajectory,
            '/arm_controller/joint_trajectory',
            10
        )

        self.timer = self.create_timer(8.0, self.send_trajectory)
        self.sent = False

    def send_trajectory(self):

        if self.sent:
            return

        msg = JointTrajectory()

        msg.joint_names = [
            'shoulder_pan_joint',
            'shoulder_lift_joint',
            'elbow_joint',
            'wrist_joint',
            'left_finger_joint',
            'right_finger_joint'
        ]

        point = JointTrajectoryPoint()

        point.positions = [
            0.881,
            0.081,
            1.869,
            -0.450,
            0.0,
            0.0
        ]

        point.velocities = [
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0
        ]

        point.time_from_start = Duration(
            sec=5,
            nanosec=0
        )

        msg.points.append(point)

        self.publisher.publish(msg)

        self.get_logger().info("Trajectory sent!")

        self.sent = True


def main(args=None):

    rclpy.init(args=args)

    node = CustomIKController()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()