import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient

from nav2_msgs.action import FollowWaypoints
from geometry_msgs.msg import PoseStamped


class WaypointPatroller(Node):

    def __init__(self):
        super().__init__('waypoint_patroller')

        self._action_client = ActionClient(
            self,
            FollowWaypoints,
            '/follow_waypoints'
        )

        self.get_logger().info('Waiting for FollowWaypoints action server...')
        self._action_client.wait_for_server()

        self.previous_waypoint = -1

        self.send_waypoints()

    def send_waypoints(self):

        goal_msg = FollowWaypoints.Goal()

        waypoints = []

        # ---------------- Waypoint 1 ----------------
        pose1 = PoseStamped()
        pose1.header.frame_id = "map"
        pose1.pose.position.x = -1.975345566344196
        pose1.pose.position.y = -0.19719557629016385
        pose1.pose.orientation.z = -0.879234898541853
        pose1.pose.orientation.w = 0.4763884897707936
        waypoints.append(pose1)

        # ---------------- Waypoint 2 ----------------
        pose2 = PoseStamped()
        pose2.header.frame_id = "map"
        pose2.pose.position.x = 0.8154453943696262
        pose2.pose.position.y = -2.259073110051292
        pose2.pose.orientation.z = -0.4497020939710015
        pose2.pose.orientation.w = 0.8931786084978169
        waypoints.append(pose2)

        # ---------------- Waypoint 3 ----------------
        pose3 = PoseStamped()
        pose3.header.frame_id = "map"
        pose3.pose.position.x = 0.43431359043932155
        pose3.pose.position.y = 0.7461578199596158
        pose3.pose.orientation.z = 0.962091224902366
        pose3.pose.orientation.w = 0.27272784046713133
        waypoints.append(pose3)

        goal_msg.poses = waypoints

        self.get_logger().info("Sending 3 waypoints...")

        future = self._action_client.send_goal_async(
            goal_msg,
            feedback_callback=self.feedback_callback
        )
        future.add_done_callback(self.goal_response_callback)

    def feedback_callback(self, feedback_msg):

        current = feedback_msg.feedback.current_waypoint

        if current != self.previous_waypoint:

            if self.previous_waypoint != -1:
                self.get_logger().info(
                    f"Waypoint {self.previous_waypoint + 1} Reached!"
                )

            self.get_logger().info(
                f"Navigating to Waypoint {current + 1}..."
            )

            self.previous_waypoint = current   

    def goal_response_callback(self, future):

        goal_handle = future.result()

        if not goal_handle.accepted:
            self.get_logger().info("Goal rejected")
            return

        self.get_logger().info("Goal accepted")

        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.result_callback)

    def result_callback(self, future):

        self.get_logger().info(
            f"Waypoint {self.previous_waypoint + 1} Reached!"
        )

        self.get_logger().info("Mission Complete!")

        rclpy.shutdown()

def main(args=None):

    rclpy.init(args=args)

    node = WaypointPatroller()

    rclpy.spin(node)


if __name__ == '__main__':
    main()