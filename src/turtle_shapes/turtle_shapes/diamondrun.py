import rclpy 
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math 
class DiamondRun(Node):
    def __init__(self):
        super().__init__('diamond_run')
        self.cmd_vel_pub = self.create_publisher(Twist,'/turtle1/cmd_vel',10)
        self.diamond_timer = self.create_timer(0.5,self.send_velocity_command)
        self.counter=-5.0
        self.sides_done=0
    def send_velocity_command(self):
        if self.sides_done==4:
            self.diamond_timer.cancel()
            return
        msg=Twist()
        if self.counter<0.0:
            msg.linear.x=0.0
            msg.angular.z=(math.pi)/20
            self.counter+=0.5
        elif self.counter<3.0:
            msg.linear.x=1.0
            msg.angular.z=0.0
            self.counter+=0.5
        elif self.counter<13.0 and self.sides_done<3:
            msg.linear.x=0.0
            msg.angular.z=(math.pi)/20
            self.counter+=0.5
        elif self.counter<13.0 and self.sides_done==3:
            msg.linear.x=0.0
            msg.angular.z=(math.pi)/40
            self.counter+=0.5
        else:
            self.counter=0.0
            self.sides_done+=1
        self.cmd_vel_pub.publish(msg)
def main(args=None):
    rclpy.init(args=args)
    node = DiamondRun()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


main()