#!/usr/bin/env bash
set -e
# Qt (Gazebo GUI) wants a private runtime dir.
if [ -n "${XDG_RUNTIME_DIR}" ] && [ ! -d "${XDG_RUNTIME_DIR}" ]; then
  mkdir -p "${XDG_RUNTIME_DIR}" && chmod 700 "${XDG_RUNTIME_DIR}"
fi
source "/opt/ros/${ROS_DISTRO:-jazzy}/setup.bash"
if [ -f "${WS:-/ros2_ws}/install/setup.bash" ]; then
  source "${WS:-/ros2_ws}/install/setup.bash"
fi
exec "$@"
