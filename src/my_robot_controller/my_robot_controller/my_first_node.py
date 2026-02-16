#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
# 1. Импортируем специальный тип данных для движения
from geometry_msgs.msg import Twist 

class MyNode(Node):
    def __init__(self):
        super().__init__("first_node")
        
        # 2. Создаем Издателя (Publisher)
        # Он будет отправлять сообщения типа Twist в топик /turtle1/cmd_vel
        # 10 — это размер очереди (на случай плохой связи)
        self.cmd_vel_pub_ = self.create_publisher(Twist, "/turtle1/cmd_vel", 10)
        
        # Оставляем таймер, чтобы команда отправлялась постоянно
        self.create_timer(0.5, self.send_velocity_command)
        
        self.get_logger().info("Узел управления черепашкой запущен!")

    def send_velocity_command(self):
        # 3. Создаем объект сообщения
        msg = Twist()
        
        # Задаем скорость:
        msg.linear.x = 0.6  # Скорость вперед (метры в секунду)
        msg.angular.z = 1.0 # Скорость поворота (радианы в секунду)
        
        # 4. Публикуем сообщение в топик
        self.cmd_vel_pub_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = MyNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()