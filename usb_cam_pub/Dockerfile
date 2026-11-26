FROM ros:jazzy-ros-base

ENV DEBIAN_FRONTEND=noninteractive
ENV ROS_DISTRO=jazzy

RUN apt-get update && apt-get install -y \
    python3-colcon-common-extensions \
    python3-rosdep \
    python3-opencv \
    ros-jazzy-image-view \
    v4l-utils \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace

COPY usb_cam_pub ./src/usb_cam_pub

RUN apt-get update && \
    rosdep update && \
    /bin/bash -c "source /opt/ros/jazzy/setup.bash && \
    rosdep install --from-paths src --ignore-src -r -y && \
    colcon build" && \
    rm -rf /var/lib/apt/lists/*

COPY entrypoint.sh /entrypoint.sh
COPY docker_start.sh /docker_start.sh

RUN chmod +x /entrypoint.sh /docker_start.sh

ENTRYPOINT ["/entrypoint.sh"]

CMD ["/docker_start.sh"]