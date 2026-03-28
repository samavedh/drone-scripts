import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class AltitudePublisher(Node):

    def __init__(self):
        super().__init__('altitude_publisher')
        self.altitude_pub = self.create_publisher(Float32, '/altitude',10)

        self.timer = self.create_timer(1,self.publish_altitude)
        self.altitude = 0.0

    def publish_altitude(self):
        msg = Float32()
        msg.data = self.altitude
        self.altitude_pub.publish(msg)
        self.get_logger().info(f'Altitude: {msg.data}')
        self.altitude+=1
    
def main(args=None):
    rclpy.init(args=args)
    node= AltitudePublisher()

    rclpy.spin(node)
    node.destroy_node()

    rclpy.shutdown()
if __name__ == '__main__':
    main()



