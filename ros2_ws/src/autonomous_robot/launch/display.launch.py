
import os

from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import Command
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():

    package_path = get_package_share_directory('autonomous_robot')

    urdf_file = os.path.join(
        package_path,
        'description',
        'urdf',
        'robot.urdf'
    )

    with open(urdf_file, 'r') as file:
        robot_description = file.read()

    return LaunchDescription([

        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            parameters=[{
                'robot_description': robot_description
            }]
        ),
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            name='joint_state_publisher_gui'
        ),
                Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            name='base_frame_connector',
            arguments=[
                '--x', '0',
                '--y', '0',
                '--z', '0',
                '--roll', '0',
                '--pitch', '0',
                '--yaw', '0',
                '--frame-id', 'autonomous_robot/base_link',
                '--child-frame-id', 'base_link'
            ]
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2'
        )

    ])
