#!/bin/bash
set -e

source /opt/ros/${ROS_DISTRO}/setup.bash
source /workspace/install/setup.bash

echo "Starting ROS 2 USB Camera Publisher..."

ros2 launch usb_cam_pub camera.launch.py camera_device:=/dev/camera &
PUBLISHER_PID=$!

sleep 2

echo "Starting Camera Viewer..."

ros2 run image_view image_view --ros-args -r image:=/camera/image_raw

wait $PUBLISHER_PID