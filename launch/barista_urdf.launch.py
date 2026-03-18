
from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
import os
from ament_index_python.packages import get_package_share_path

def generate_launch_description():

    rviz_config_path = os.path.join(get_package_share_path('barista_robot_description'),
                                    'config', 'config.rviz')
    
    package_path = get_package_share_directory('barista_robot_description')
    gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(package_path, 'launch', 'empty_world.launch.py')
        )
    )

    spawn_robot_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(package_path, 'launch', 'spawn_robot.launch.py')
        )
    )

    rviz2_node = Node(
        package="rviz2",
        executable="rviz2",
        arguments=['-d', rviz_config_path]
    )

    static_tf = Node(
    package='tf2_ros',
    executable='static_transform_publisher',
    name='gazebo_laser_tf',
    arguments=[
        '0', '0', '0',   # translation (adjust if needed)
        '0', '0', '0',   # rotation
        'laser_link',   # parent
        'barista_robot/base_footprint/gpu_lidar'  # child
    ]
    )

    return LaunchDescription([
        gazebo_launch,
        spawn_robot_launch,
        static_tf,
        rviz2_node
    ])
