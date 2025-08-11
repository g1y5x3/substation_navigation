from pathlib import Path
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    # Get the package share directory as a Path object
    spot_driver_pkg_path = Path(get_package_share_directory('spot_minimal_driver'))

    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen'
    )

    static_tf_pub_node = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='static_world_to_wall',
        arguments=['-0.10795', '0.0', '0.1397', '-1.57', '-1.57', '0', 'world', 'wall']
    )

    map_localizer_node = Node(
        package='map_localization',
        executable='map_localizer_node',
        name='map_localizer_node',
        output='screen'
    )

    spot_driver_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            # Use the / operator to join paths and str() to convert back to a string
            str(spot_driver_pkg_path / 'launch' / 'spot_driver.launch.py')
        )
    )

    return LaunchDescription([
        rviz_node,
        static_tf_pub_node,
        map_localizer_node,
        spot_driver_launch,
    ])