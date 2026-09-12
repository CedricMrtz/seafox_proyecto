from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    turtle_go_to_node = Node(
        package="turtlebot_pkg",
        executable="turtle_go_to_coords",
    )

    turtlesim = Node(
        package="turtlesim",
        executable="turtlesim_node",
        name="turtlesim",
        output="screen",
    )

    return LaunchDescription(
        [
            # send_coords_node,
            turtlesim,
        ]
    )
