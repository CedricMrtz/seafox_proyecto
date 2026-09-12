from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    subscriber_node = Node(
        package="seafox_pkg",
        executable="Subscriber_Node",
    )

    turtlesim = Node(
        package="turtlesim",
        executable="turtlesim_node",
        name="turtlesim",
        output="screen",
    )

    return LaunchDescription(
        [
            subscriber_node,
            turtlesim,
        ]
    )
