# ROS 2 Jazzy Docker for Jetson

This directory contains the Docker configuration for running ROS 2 Jazzy on the Jetson Orin Nano.

## Files
- `Dockerfile`: Defines the image build process.
- `docker-compose.yml`: Orchestrates the container.

## Configuration Details

### Network & Display
- **Network**: Uses `host` networking to simplify communication with hardware and other processes.
- **Display**: Configured for X11 forwarding to allow GUI applications (like Rviz or RQT) to display on the host.
  - *Note: There are known issues with multi-X11 forwarding which need to be fixed.*

### RMW Implementation
- We are currently using **`rmw_cyclonedds_cpp`**.
- This enables the ROS 2 Jazzy environment inside the Docker container to communicate with the ROS 2 Humble environment running natively on the Jetson Orin.
- *Note: This RMW selection is under research and is not final.*

## Usage

The container is named `ros2-jazzy-jetson`.

### Starting the Container
Ideally, use `docker compose up -d` (or your preferred startup method defined in the project scripts).

**Important:** Do not run `docker compose down` unless you strictly intend to stop and remove the container. This will kill the environment.

### Entering the Container
We use an alias `docker_ros` for convenience:

```bash
docker_ros
```

This is equivalent to running:
```bash
docker exec -it ros2-jazzy-jetson bash
```
