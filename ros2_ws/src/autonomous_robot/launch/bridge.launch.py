
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        name='ros_gz_bridge',
        arguments=[
            '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
            '/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist',
            '/model/autonomous_robot/odometry@nav_msgs/msg/Odometry[gz.msgs.Odometry',
            '/model/autonomous_robot/tf@tf2_msgs/msg/TFMessage[gz.msgs.Pose_V',
            '/scan@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan',
        ],
        remappings=[
            ('/model/autonomous_robot/odometry', '/odom'),
            ('/model/autonomous_robot/tf', '/tf'),
        ],
        output='screen'
    )

    return LaunchDescription([
        bridge
    ])
