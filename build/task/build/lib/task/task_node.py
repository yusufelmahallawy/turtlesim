import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import String
from pynput import keyboard

class TaskNode(Node):
    def __init__(self):
        super().__init__('task_node')
        self.cmd_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.color_sub = self.create_subscription(String, 'detected_color', self.color_callback, 10)
        
        self.listener = keyboard.Listener(on_press=self.on_press)
        self.listener.start()
        print("Task Node started! Use W, A, S, D to steer. Exit with Ctrl+C.")

    def on_press(self, key):
        msg = Twist()
        try:
            if key.char == 'w':
                msg.linear.x = 0.5   
            elif key.char == 's':
                msg.linear.x = -0.5  
            elif key.char == 'a':
                msg.angular.z = 0.5  
            elif key.char == 'd':
                msg.angular.z = -0.5 
            else:
                return  
                
            self.cmd_pub.publish(msg)
            print(f"Published - Lin: {msg.linear.x}, Ang: {msg.angular.z}")
        except AttributeError:
            pass

    def color_callback(self, msg):
        print(f"Logged Sensor Color: {msg.data}")

def main(args=None):
    rclpy.init(args=args)
    node = TaskNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        print("\nShutting down...")
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()

