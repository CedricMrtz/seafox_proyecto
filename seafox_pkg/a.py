import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist


class Subscriber(Node):
    def __init__(self):
        super().__init__("Subscriber_Node")
        self.subscriber = self.create_subscription(Pose, "/turtle1/pose", self.callback, 10)
        self.publisher = self.create_publisher(Twist, "/turtle1/cmd_vel", 10)


    def callback(self, msg):
        self.get_logger().info("Adios")
        self.get_logger().info(f"x: {msg.x}, y: {msg.y}, theta: {msg.theta}")
        msg = Twist()
        msg.linear.x = 1.0
        self.publisher.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = Subscriber()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
