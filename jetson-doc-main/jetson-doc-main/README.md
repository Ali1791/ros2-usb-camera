# Jetson Doc

This repository contains documentation and resources for developing on the Jetson Orin Nano.

## Table of Contents

### 1. [Embedded Development](embedded/README.md)
Learn about the hardware interfaces of the Jetson Orin Nano, including:
- **40-pin Expansion Header** (GPIO, PWM, I2C, SPI, UART)
- **24-pin CSI Connector** (Camera)
- **M.2 Key E Slot**
- How to configure pins using `jetson-io`.
- Troubleshooting GPIO permissions.
- Python code examples for hardware control.

### 2. [Docker Setup](docker/README.md)
Instructions for the ROS 2 Jazzy Docker environment (`ros2-jazzy-jetson`):
- Setup and configuration (Dockerfile, docker-compose).
- Host networking and X11 forwarding.
- Communication between ROS 2 Jazzy (Docker) and ROS 2 Humble (Host) using `dds_cyclone_cpp`.
- Usage commands (`docker_ros`).