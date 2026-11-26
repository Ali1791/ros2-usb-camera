#!/bin/bash

source /opt/ros/jazzy/setup.bash
source /workspace/install/setup.bash

echo "Starting Camera Publisher..."

ros2 launch usb_cam_pub camera.launch.py camera_index:=0 &

CAMERA_PID=$!

cleanup() {
    echo "Stopping Camera Publisher..."
    kill "$CAMERA_PID" 2>/dev/null || true
}

trap cleanup EXIT INT TERM

sleep 3

echo "Starting Image Viewer..."

ros2 run image_view image_view --ros-args -r image:=/camera/image_raw

wait "$CAMERA_PID"