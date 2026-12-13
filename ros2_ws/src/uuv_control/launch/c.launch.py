"""Exercise C: periscope mast FSM, trapezoidal trajectory, IMU stabilization."""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import LifecycleNode


def generate_launch_description():
    cfg = os.path.join(get_package_share_directory('uuv_control'), 'config', 'c_periscope.yaml')
    return LaunchDescription([
        LifecycleNode(
            package='uuv_control',
            executable='periscope_node',
            name='periscope',
            namespace='',
            parameters=[cfg],
            output='screen',
        ),
    ])
