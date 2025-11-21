import sys

from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel

# Import Class ที่เราเขียนแยกไว้
from views.login_view import LoginWidget
from views.dashboard_view import DashboardWidget

# สร้างหน้าต่างจำลอง สมมติว่าเป็นหน้าโปรแกรมหลักที่จะโชว์หลัง Login
class MainAppWindow(QMainWindow):
    def __init__(self, username):
        super().__init__()
        self.setWindowTitle("Main Dashboard")
        self.resize(400, 300)
        
        label = QLabel(f"Hello, {username}!\nWelcome to the Dashboard", self)
        label.setAlignment(sys.modules['PyQt6.QtCore'].Qt.AlignmentFlag.AlignCenter)
        self.setCentralWidget(label)

# ตัวจัดการหลัก (Controller)
def main():
    app = QApplication(sys.argv)

    # 1. สร้างหน้า Login
    login_window = LoginWidget()

    # 2. กำหนด Logic: ถ้า Login สำเร็จ (รับ Signal) ให้ทำฟังก์ชัน open_dashboard
    def open_dashboard(username):
        # สร้างหน้า Dashboard และเก็บใส่ตัวแปร (ต้องมี self หรือ global ไม่งั้นหน้าต่างจะปิดทันที)
        # ใน function นี้เราจะใช้เทคนิคเก็บ reference ไว้ที่ app
        app.dashboard = DashboardWidget(username) 
        app.dashboard.show()
        
        # ปิดหน้า Login
        login_window.close()

        # --- ส่วนที่เพิ่มใหม่: จัดการเมื่อกด Logout ---
        def handler_logout():
            # ปิดหน้า Dashboard
            app.dashboard.close()

            # เคลียร์ช่องรหัสผ่านเดิม (เพื่อความปลอดภัย)
            login_window.username_input.clear()
            login_window.password_input.clear()

            # เปิดหน้า Login กลับมาใหม่
            login_window.show()
        
        # เชื่อม Signal จาก Dashboard เข้ากับฟังก์ชัน Logout
        app.dashboard.logout_signal.connect(handler_logout)

    # เชื่อม Signal จากไฟล์ login_view.py
    login_window.login_success.connect(open_dashboard)

    # 3. เริ่มต้นแสดงหน้า Login
    login_window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()