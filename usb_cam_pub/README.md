# USB Camera Publisher

A simple ROS 2 Jazzy project that captures images from a USB camera and displays the live camera feed using Docker.

All ROS 2 packages and dependencies run inside Docker, so you don't need to install ROS 2 on your machine.

## Project Structure

```text
usb_cam_pub/
├── docker-compose.yml
├── Dockerfile
├── docker_start.sh
├── entrypoint.sh
├── README.md
└── usb_cam_pub/
    ├── launch/
    │   └── camera.launch.py
    ├── package.xml
    ├── resource/
    ├── setup.cfg
    ├── setup.py
    └── usb_cam_pub/
        ├── camera_publisher.py
        └── __init__.py
```

## Requirements

Before starting, make sure you have:

- Ubuntu Linux.
- Docker installed.
- Docker Compose installed.
- A USB camera connected to your computer.
- An active desktop session to display the camera feed.

**Note:** ROS 2 does not need to be installed on your host machine.

## Setup & Run

### 1. Clone the Repository

```bash
git clone <REPOSITORY_URL>
cd usb_cam_pub
```

### 2. Connect Your Camera

Connect your USB camera to your computer.

Check that Ubuntu detects it:

```bash
ls /dev/video*
```

You should see one or more video devices, such as:

```text
/dev/video0
/dev/video1
/dev/video2
```

The current project configuration uses `/dev/video2` on the host and maps it to `/dev/video0` inside Docker.

If your camera uses a different device, update the device mapping in `docker-compose.yml`.

### 3. Allow Display Access

Run:

```bash
xhost +si:localuser:root
```

This allows the Docker container to display the camera window on your Ubuntu desktop.

### 4. Build and Run the Project

From the project directory, run:

```bash
docker compose up --build
```

Docker will build the image and start the container.

The camera publisher and image viewer will start automatically.

**You should now see the live camera feed in a window on your screen.**

## Useful Commands

Stop the project:

```bash
Ctrl + C
```

Remove the container:

```bash
docker compose down
```

Start the project again without rebuilding:

```bash
docker compose up
```

View logs:

```bash
docker compose logs -f
```

## ROS 2 Topic

The camera publishes images to:

```text
/camera/image_raw
```

Message type:

```text
sensor_msgs/msg/Image
```

## Notes

- Always connect the camera before starting the container.
- Camera device paths may differ between computers.
- The current display configuration is intended for Ubuntu desktop environments using X11.
- ROS 2 Jazzy and all required dependencies are already installed inside Docker.