import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
ALTITUDE_THRESHOLD=50 
class AltitudeMonitor(Node):

    def __init__(self):
        super().__init__('altitude_monitor')
        self.altitude_sub = self.create_subscription(Float32, '/altitude',self.altitude_callback,10)

    def altitude_callback(self,msg):
        self.altitude = msg.data
        if self.altitude < ALTITUDE_THRESHOLD :
            self.get_logger().info(f'Altitude: {msg.data}')
        else:
            self.get_logger().warn(f'ALTITUDE TOO BIG : {msg.data}')
    
def main(args=None):
    rclpy.init(args=args)
    node= AltitudeMonitor()

    rclpy.spin(node)
    node.destroy_node()

    rclpy.shutdown()
if __name__ == '__main__':
    main()