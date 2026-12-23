# Universal ROS 2 USB Camera Docker Setup

One Docker Compose file and one Dockerfile for Linux-based rover computers. The same project can be built natively on an x86_64 laptop, Raspberry Pi, or NVIDIA Jetson. Each device builds an image for its own CPU architecture and ROS 2 version.

## 1. Requirements

- Ubuntu/Linux with Docker Engine and Docker Compose plugin.
- A V4L2 USB camera.
- For ROS 2 communication between rover computers, connect them to a network that allows DDS multicast traffic.
- On Jetson, install and configure NVIDIA Container Toolkit on the host before selecting the NVIDIA runtime.

## 2. Configure the device

Edit `.env` before building.

| Setting | Laptop (Ubuntu 24.04) | Jetson Orin (JetPack 6 / Ubuntu 22.04) |
|---|---|---|
| `ROS_DISTRO` | `jazzy` | `humble` |
| `DOCKER_RUNTIME` | `runc` | `nvidia` |
| `CAMERA_DEVICE` | Host camera path | Host camera path |
| `VIDEO_GID` | Host video group ID | Host video group ID |

For a normal Ubuntu PC, find the camera and group ID:

```bash
ls -l /dev/v4l/by-id/
ls -l /dev/video*
getent group video | cut -d: -f3
```

Set `CAMERA_DEVICE` to the correct `/dev/v4l/by-id/...` link or `/dev/videoN` in `.env`. The current `.env` is set to `/dev/video2` for the Rapoo camera used during setup.

On Jetson Orin with JetPack 6, change at least:

```env
ROS_DISTRO=humble
DOCKER_RUNTIME=nvidia
```

Then set `CAMERA_DEVICE` and `VIDEO_GID` to values from the Jetson itself. Do not copy the laptop's device path or group ID blindly.

## 3. Build and run

From this directory:

```bash
docker compose up --build
```

The same command is used on each Linux device. Docker builds the image using that device's native architecture and the ROS distribution selected in `.env`.

Stop the container with `Ctrl+C`, or run:

```bash
docker compose down
```

## 4. Arduino / serial device

The Compose file reserves `/dev/arduino` inside the container. By default it maps `/dev/null`, so the container can start when no Arduino is connected.

When an Arduino is connected, find its stable device path:

```bash
ls -l /dev/serial/by-id/
```

Set `SERIAL_DEVICE` in `.env` to the real path, for example:

```env
SERIAL_DEVICE=/dev/serial/by-id/usb-Your_Arduino_Name
```

Also set `DIALOUT_GID` to the host's serial-device group ID (often the `dialout` group):

```bash
getent group dialout | cut -d: -f3
```

Recreate the container after changing `.env`:

```bash
docker compose down
docker compose up --build
```

The camera publisher itself does not read the Arduino; `/dev/arduino` is available for a serial/ROS node that you add to the rover application.

## 5. ROS 2 communication between rover devices

This Compose file uses Linux host networking. It is chosen here because ROS 2 DDS discovery between separate rover computers is generally easier with the container using the host network interface directly.

For ROS 2 nodes on different computers:

- Put the computers on the same reachable network (Ethernet is preferable for the rover).
- Use the same `ROS_DOMAIN_ID` on all devices.
- Use compatible ROS 2 message definitions and preferably the same RMW implementation.
- Ensure the network/firewall allows DDS UDP traffic and multicast discovery.

Host networking does not guarantee discovery if the Wi-Fi/router/switch blocks multicast. If discovery fails, test the network and configure DDS peers/discovery explicitly. Do not assume that opening one fixed port is enough for default DDS discovery.

## 6. NVIDIA / Jetson note

`DOCKER_RUNTIME=nvidia` selects the NVIDIA runtime configured on the Jetson host. NVIDIA runtime access does not automatically make this camera publisher use CUDA: the current publisher captures frames through OpenCV/V4L2. It is available for other rover nodes that need Jetson GPU access.

## 7. ROS 2 topics

- `/camera/image_raw` — `sensor_msgs/msg/Image`
- `/camera/image_raw/compressed` — `sensor_msgs/msg/CompressedImage`

Useful commands:

```bash
docker compose logs -f
docker exec -it usb_camera bash
docker compose down
```

## Security and hardware access

- No `privileged: true`.
- No mount of the entire host `/dev` directory.
- Only the selected camera and the configured serial device are passed into the container.
- The setup targets Linux hosts because it uses host networking.
