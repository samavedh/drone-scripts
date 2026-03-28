import rclpy 
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math 
class spiral(Node):
    def __init__(self):
        super().__init__('spiral')
        self.cmd_vel_pub = self.create_publisher(Twist,'/turtle1/cmd_vel',10)
        self.spiral_timer = self.create_timer(0.01,self.send_velocity_command)
        
        self.v=2.0
        self.r0=0.5
        self.k=0.1

        self.theta=0.0
    def send_velocity_command(self):
        r=self.r0+self.k*self.theta
        omega=self.v/r
        msg=Twist()
        msg.linear.x=self.v
        msg.angular.z=omega
        self.theta+=omega*0.01
        if self.theta>=6*(math.pi):
            self.spiral_timer.cancel()
        self.cmd_vel_pub.publish(msg)
        
def main(args=None):
    rclpy.init(args=args)
    node = spiral()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


main()