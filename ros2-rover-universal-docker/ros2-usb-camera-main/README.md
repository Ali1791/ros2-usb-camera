# ROS 2 USB Camera for Rover

The `usb_cam_pub` directory contains the universal Docker setup. It uses one Docker Compose file and one Dockerfile for Linux-based rover computers.

Configure `.env` for the current device, then run:

```bash
cd usb_cam_pub
docker compose up --build
```

See [`usb_cam_pub/README.md`](usb_cam_pub/README.md) for laptop, Raspberry Pi, Jetson, camera, serial, and ROS 2 network configuration.
