FROM arm64v8/ros:jazzy-ros-base

# Set environment variables
ENV DEBIAN_FRONTEND=noninteractive
ENV ROS_DISTRO=jazzy
ENV RMW_IMPLEMENTATION=rmw_cyclonedds_cpp

# Install additional tools, device access utilities, and Cyclone DDS
RUN apt-get update && apt-get install -y \
    nano \
    vim \
    git \
    wget \
    curl \
    python3-pip \
    udev \
    usbutils \
    i2c-tools \
    can-utils \
    libusb-1.0-0 \
    ros-jazzy-rmw-cyclonedds-cpp \
    && rm -rf /var/lib/apt/lists/*

# Add user to dialout group for serial access
RUN usermod -a -G dialout root

# Setup ROS2 workspace
WORKDIR /home/jetson-mind

# Source ROS2 setup in bashrc
RUN echo "source /opt/ros/jazzy/setup.bash" >> ~/.bashrc \
    && echo "export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp" >> ~/.bashrc

CMD ["/bin/bash"]
