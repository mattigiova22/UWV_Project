# Proteo UUV challenge - single reproducible environment
# Ubuntu 24.04 (noble) + ROS 2 Jazzy + Gazebo Harmonic (via ros_gz) + Eigen + gtest
FROM osrf/ros:jazzy-desktop

ENV DEBIAN_FRONTEND=noninteractive \
    ROS_DISTRO=jazzy \
    WS=/ros2_ws

SHELL ["/bin/bash", "-o", "pipefail", "-c"]

# 1) Refresh the ROS apt source + signing key. Older osrf images ship an
#    expired key, so `apt-get update` silently drops packages.ros.org and
#    packages such as ros-jazzy-ros-gz appear "not found".
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates \
 && ROS_APT_SOURCE_VERSION=$(curl -fsSL https://api.github.com/repos/ros-infrastructure/ros-apt-source/releases/latest \
      | grep -F '"tag_name"' | awk -F'"' '{print $4}') \
 && curl -fsSL -o /tmp/ros2-apt-source.deb \
      "https://github.com/ros-infrastructure/ros-apt-source/releases/download/${ROS_APT_SOURCE_VERSION}/ros2-apt-source_${ROS_APT_SOURCE_VERSION}.$(. /etc/os-release && echo "$VERSION_CODENAME")_all.deb" \
 && rm -f /etc/apt/sources.list.d/ros2.sources /etc/apt/sources.list.d/ros2-latest.list \
          /usr/share/keyrings/ros2-latest-archive-keyring.gpg \
 && apt-get install -y /tmp/ros2-apt-source.deb \
 && rm -f /tmp/ros2-apt-source.deb \
 && rm -rf /var/lib/apt/lists/*

# 2) Simulation, build and analysis dependencies.
#    ros-jazzy-ros-gz pulls Gazebo Harmonic (the Jazzy-paired Gazebo release).
RUN apt-get update && apt-get install -y --no-install-recommends \
      ros-${ROS_DISTRO}-ros-gz \
      ros-${ROS_DISTRO}-xacro \
      ros-${ROS_DISTRO}-rosbag2-storage-mcap \
      ros-${ROS_DISTRO}-plotjuggler-ros \
      ros-${ROS_DISTRO}-ament-cmake-gtest \
      libeigen3-dev \
      libgtest-dev \
      python3-colcon-common-extensions \
      python3-matplotlib \
      python3-pandas \
      x11-apps \
      mesa-utils \
 && rm -rf /var/lib/apt/lists/*

COPY docker/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh \
 && echo "source /opt/ros/${ROS_DISTRO}/setup.bash" >> /root/.bashrc \
 && echo "[ -f ${WS}/install/setup.bash ] && source ${WS}/install/setup.bash" >> /root/.bashrc

WORKDIR ${WS}
COPY ros2_ws/src ${WS}/src

# Build once at image creation so `docker compose run test` / `sim` work out of the box.
# (In the dev service the source is bind-mounted and rebuilt on demand.)
RUN source /opt/ros/${ROS_DISTRO}/setup.bash \
 && colcon build --cmake-args -DCMAKE_BUILD_TYPE=Release

ENTRYPOINT ["/entrypoint.sh"]
CMD ["bash"]
