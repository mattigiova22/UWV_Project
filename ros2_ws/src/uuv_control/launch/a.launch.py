"""Exercise A: 6-DOF stabilization + thruster allocation."""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import LifecycleNode


def generate_launch_description():
    cfg = os.path.join(get_package_share_directory('uuv_control'), 'config', 'a_controller.yaml')
    return LaunchDescription([
        LifecycleNode(
            package='uuv_control',
            executable='uuv_controller_node',
            name='uuv_controller',
            namespace='',
            parameters=[cfg],
            output='screen',
        ),
    ])
