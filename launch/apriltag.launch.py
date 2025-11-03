#!/usr/bin/env python3

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    # Declare arguments
    config_file_arg = DeclareLaunchArgument(
        'config_file',
        default_value=PathJoinSubstitution([
            FindPackageShare('apriltag_ros'),
            'cfg',
            'tags_36h11.yaml'
        ]),
        description='Path to AprilTag configuration file'
    )

    image_topic_arg = DeclareLaunchArgument(
        'image_topic',
        default_value='/camera/image_rect',
        description='Rectified image topic to subscribe to'
    )

    camera_info_topic_arg = DeclareLaunchArgument(
        'camera_info_topic',
        default_value='/camera/camera_info',
        description='Camera info topic to subscribe to'
    )

    namespace_arg = DeclareLaunchArgument(
        'namespace',
        default_value='apriltag',
        description='Namespace for the apriltag node'
    )

    # AprilTag node
    apriltag_node = Node(
        package='apriltag_ros',
        executable='apriltag_node',
        name='apriltag',
        namespace=LaunchConfiguration('namespace'),
        parameters=[LaunchConfiguration('config_file')],
        remappings=[
            ('image_rect', LaunchConfiguration('image_topic')),
            ('camera_info', LaunchConfiguration('camera_info_topic')),
        ],
        output='screen'
    )

    return LaunchDescription([
        config_file_arg,
        image_topic_arg,
        camera_info_topic_arg,
        namespace_arg,
        apriltag_node,
    ])
