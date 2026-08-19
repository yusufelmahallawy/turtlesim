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
        
        print("Task Node started. Use W, A, S, D to move. Press Ctrl+C in terminal to exit.")

    def on_press(self, key):
        msg = Twist()
        try:
            if key.char == 'w':
                msg.linear.x = 2  
            elif key.char == 's':
                msg.linear.x = -2  
            elif key.char == 'a':
                msg.angular.z = 2  
            elif key.char == 'd':
                msg.angular.z = -2 
            else:
                return  
                
            self.cmd_pub.publish(msg)
            print(f"Moving: Linear {msg.linear.x}, Angular {msg.angular.z}")
            
        except AttributeError:
            pass

    def color_callback(self, msg):
        print(f"Detected Color: {msg.data}")

def main(args=None):
    rclpy.init(args=args)
    node = TaskNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        print("\nShutting down Task Node...")
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()


#to run use this command to make sure cmd_vel shares to turtlesim   >> ros2 run task task_node --ros-args -r cmd_vel:=/turtle1/cmd_vel