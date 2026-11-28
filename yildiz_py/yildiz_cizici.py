import math
import time

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from std_srvs.srv import Empty
from turtlesim.msg import Pose


class YildizCizici(Node):
    def __init__(self):
        super().__init__('yildiz_cizici')

        self.declare_parameter('kenar', 4.0)
        self.kenar = float(self.get_parameter('kenar').value)

        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.sub = self.create_subscription(
            Pose, '/turtle1/pose', self.pose_callback, 10
        )
        self.clear_client = self.create_client(Empty, '/clear')

        self.x = 0.0
        self.y = 0.0
        self.yaw = 0.0

    def pose_callback(self, msg):
        self.x = msg.x
        self.y = msg.y
        self.yaw = msg.theta

    def bekle(self, sure=0.1):
        bitis = time.monotonic() + sure
        while True:
            kalan = bitis - time.monotonic()
            if kalan <= 0:
                break
            rclpy.spin_once(self, timeout_sec=kalan)

    def clear_screen(self):
        if self.clear_client.wait_for_service(timeout_sec=2.0):
            req = Empty.Request()
            future = self.clear_client.call_async(req)
            rclpy.spin_until_future_complete(self, future, timeout_sec=2.0)

    def move(self, speed, distance, is_forward=True):
        msg = Twist()
        msg.linear.x = abs(speed) if is_forward else -abs(speed)
        x0, y0 = self.x, self.y
        while True:
            self.pub.publish(msg)
            self.bekle(0.05)
            if math.hypot(self.x - x0, self.y - y0) >= distance:
                break
        msg.linear.x = 0.0
        self.pub.publish(msg)

    def rotate(self, hiz_derece, goreli_derece, saat_yonu):
        msg = Twist()
        hiz = math.radians(abs(hiz_derece))
        msg.angular.z = -hiz if saat_yonu else hiz
        t0 = time.monotonic()
        while True:
            self.pub.publish(msg)
            self.bekle(0.05)
            donen = (time.monotonic() - t0) * abs(hiz_derece)
            if donen >= goreli_derece:
                break
        msg.angular.z = 0.0
        self.pub.publish(msg)

    def go_to_goal(self, x_goal, y_goal):
        msg = Twist()
        while True:
            mesafe = math.hypot(x_goal - self.x, y_goal - self.y)
            istenen = math.atan2(y_goal - self.y, x_goal - self.x)
            hata = istenen - self.yaw
            hata = math.atan2(math.sin(hata), math.cos(hata))
            msg.linear.x = min(2.0, 0.9 * mesafe)
            msg.angular.z = 4.1 * hata
            self.pub.publish(msg)
            self.bekle(0.05)
            if mesafe < 0.02:
                break
        msg.linear.x = 0.0
        msg.angular.z = 0.0
        self.pub.publish(msg)

    def set_desired_orientation(self, hiz_derece, hedef_derece):
        goreli = math.radians(hedef_derece) - self.yaw
        goreli = math.atan2(math.sin(goreli), math.cos(goreli))
        saat_yonu = goreli < 0
        self.rotate(hiz_derece, abs(math.degrees(goreli)), saat_yonu)

    def draw_star(self, hiz=2.0, donus_hizi=20.0):
        for _ in range(5):
            self.move(hiz, self.kenar, True)
            self.rotate(donus_hizi, 144.0, False)

def main(args=None):
    rclpy.init(args=args)
    node = YildizCizici()
    node.bekle(1.5)

    node.clear_screen()

    node.go_to_goal(3.0, 3.0)
    node.set_desired_orientation(30.0, 0.0)

    node.draw_star(hiz=2.0, donus_hizi=20.0)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
