#!/usr/bin/env bash
set -e
source "/opt/ros/${ROS_DISTRO:-jazzy}/setup.bash"
if [ -f "${WS:-/ros2_ws}/install/setup.bash" ]; then
  source "${WS:-/ros2_ws}/install/setup.bash"
fi
exec "$@"
