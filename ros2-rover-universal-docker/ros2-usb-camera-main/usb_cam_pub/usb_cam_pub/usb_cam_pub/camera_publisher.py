import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, CompressedImage
from cv_bridge import CvBridge
import cv2
import numpy as np


class UsbCameraPublisher(Node):
    def __init__(self):
        super().__init__('usb_camera_publisher')

        # Declare parameters with default values
        self.declare_parameter('camera_device', '/dev/camera')
        self.declare_parameter('camera_index', 0)  # Backward compatibility
        self.declare_parameter('fps', 30.0)
        self.declare_parameter('frame_id', 'camera_optical_frame')
        self.declare_parameter('jpeg_quality', 80)

        # Retrieve parameters
        self.camera_device = self.get_parameter('camera_device').get_parameter_value().string_value
        self.fps = self.get_parameter('fps').get_parameter_value().double_value
        self.frame_id = self.get_parameter('frame_id').get_parameter_value().string_value
        self.jpeg_quality = self.get_parameter('jpeg_quality').get_parameter_value().integer_value

        # Publishers for raw and compressed streams
        self.raw_pub = self.create_publisher(Image, 'camera/image_raw', 10)
        self.compressed_pub = self.create_publisher(CompressedImage, 'camera/image_raw/compressed', 10)

        self.bridge = CvBridge()

        # Open the selected V4L2 device by path. This avoids relying on changing video indexes.
        self.cap = cv2.VideoCapture(self.camera_device, cv2.CAP_V4L2)
        if not self.cap.isOpened():
            self.get_logger().error(f'Failed to open camera at {self.camera_device}')
        else:
            self.get_logger().info(f'Successfully opened camera at {self.camera_device} at {self.fps} FPS')

        # Create timer based on desired FPS
        timer_period = 1.0 / self.fps if self.fps > 0 else 1.0 / 30.0
        self.timer = self.create_timer(timer_period, self.timer_callback)

    def timer_callback(self):
        if not self.cap.isOpened():
            return

        ret, frame = self.cap.read()
        if not ret:
            self.get_logger().warn('Failed to read frame from camera.', throttle_duration_sec=5.0)
            return

        now = self.get_clock().now().to_msg()

        # 1. Publish Raw Image
        if self.raw_pub.get_subscription_count() > 0:
            raw_msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
            raw_msg.header.stamp = now
            raw_msg.header.frame_id = self.frame_id
            self.raw_pub.publish(raw_msg)

        # 2. Publish Compressed Image
        if self.compressed_pub.get_subscription_count() > 0:
            compressed_msg = CompressedImage()
            compressed_msg.header.stamp = now
            compressed_msg.header.frame_id = self.frame_id
            compressed_msg.format = 'jpeg'

            encode_param = [int(cv2.IMWRITE_JPEG_QUALITY), self.jpeg_quality]
            success, encoded_img = cv2.imencode('.jpg', frame, encode_param)
            if success:
                compressed_msg.data = encoded_img.tobytes()
                self.compressed_pub.publish(compressed_msg)

    def destroy_node(self):
        if self.cap.isOpened():
            self.cap.release()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = UsbCameraPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
