import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, QoSDurabilityPolicy, QoSReliabilityPolicy
from pypcd4 import PointCloud
from sensor_msgs.msg import PointCloud2
from std_msgs.msg import Header

class MapLocalizer(Node):
    def __init__(self, pcd_filepath="hub.pcd"):
        super().__init__('map_localizer_node')
        map_qos_profile = QoSProfile(
            depth=1,    # only store the latest message
            reliability=QoSReliabilityPolicy.RELIABLE,
            durability=QoSDurabilityPolicy.TRANSIENT_LOCAL  # important for single-shot data
        )
        self.map_publisher = self.create_publisher(PointCloud2, 'map', map_qos_profile)

        self.get_logger().info(f'Loading PCD file: {pcd_filepath}')
        try:
            pc: PointCloud = PointCloud.from_path(pcd_filepath)
            print(pc.fields)
        except Exception as e:
            self.get_logger().error(f'Error loading PCD file: {e}')
            rclpy.shutdown()
            return
        self.get_logger().info(f'Map {pcd_filepath} has been successfully loaded!')

        # Convert from pcdpy4 to PointCloud2 and publish
        header = Header()
        header.frame_id ='world'
        pc_msg = pc.to_msg(header)
        self.map_publisher.publish(pc_msg)
        
def main(args=None):
    rclpy.init(args=args)
    node = MapLocalizer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()

if __name__ == '__main__':
    main()
