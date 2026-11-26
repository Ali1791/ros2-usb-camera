from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    # Declare CLI arguments
    camera_index_arg = DeclareLaunchArgument(
        'camera_index',
        default_value='0',
        description='Video device index (e.g., 0 for /dev/video0)'
    )

    fps_arg = DeclareLaunchArgument(
        'fps',
        default_value='30.0',
        description='Camera publish frame rate'
    )

    frame_id_arg = DeclareLaunchArgument(
        'frame_id',
        default_value='camera_optical_frame',
        description='Frame ID attached to published message headers'
    )

    jpeg_quality_arg = DeclareLaunchArgument(
        'jpeg_quality',
        default_value='80',
        description='JPEG compression quality (1-100)'
    )

    # Configure Node
    camera_node = Node(
        package='usb_cam_pub',
        executable='camera_publisher',
        name='usb_camera_publisher',
        output='screen',
        parameters=[{
            'camera_index': ParameterValue(LaunchConfiguration('camera_index'), value_type=int),
            'fps': ParameterValue(LaunchConfiguration('fps'), value_type=float),
            'frame_id': LaunchConfiguration('frame_id'),
            'jpeg_quality': ParameterValue(LaunchConfiguration('jpeg_quality'), value_type=int),
        }]
    )

    return LaunchDescription([
        camera_index_arg,
        fps_arg,
        frame_id_arg,
        jpeg_quality_arg,
        camera_node
    ])
