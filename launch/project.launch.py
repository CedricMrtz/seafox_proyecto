from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration, PythonExpression
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
from launch.actions import ExecuteProcess
from launch.conditions import UnlessCondition
from launch.substitutions import PathJoinSubstitution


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
