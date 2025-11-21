from PyQt6.QtWidgets import (QWidget, QLabel, QLineEdit, QPushButton, 
                             QVBoxLayout, QFormLayout, QMessageBox)
from PyQt6.QtCore import Qt, pyqtSignal

# Import Controller
from controllers.auth_controller import AuthController

class LoginWidget(QWidget):
    login_success = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("ONE STOP MART")
        self.setFixedSize(400, 300)
        
        # 1. สร้าง Instance ของ Controller เตรียมไว้ใช้งาน
        self.auth_controller = AuthController()
        
        self.setup_ui()

    def setup_ui(self):
        # ... (ส่วนการสร้าง Widgets เหมือนเดิมเป๊ะ ไม่ต้องแก้) ...
        title = QLabel("<h2>ONE STOP MART</h2>")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter Username")

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter Password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)

        self.btn_login = QPushButton("Login Now")
        self.btn_login.setCursor(Qt.CursorShape.PointingHandCursor)

        # เชื่อมปุ่มกับฟังก์ชัน validate_login ของหน้า View นี้
        self.btn_login.clicked.connect(self.validate_login)

        # Layouts setup (เหมือนเดิม) ...
        form_layout = QFormLayout()
        form_layout.addRow("Username:", self.username_input)
        form_layout.addRow("Password:", self.password_input)
        form_layout.setSpacing(20)

        main_layout = QVBoxLayout()
        main_layout.addWidget(title)
        main_layout.addLayout(form_layout)
        main_layout.addSpacing(10)
        main_layout.addWidget(self.btn_login)

        self.setLayout(main_layout)
        
        # Styles (เหมือนเดิม) ...
        self.setStyleSheet("""
            QWidget { font-size: 14px; }
            QPushButton { background-color: #0d6efd; color: white; padding: 8px; border-radius: 4px; }
            QPushButton:hover { background-color: #0b5ed7; }
        """)

    # ---------------------------------------------------------
    # ส่วนสำคัญ: ฟังก์ชันดึง Controller มาใช้งาน
    # ---------------------------------------------------------
    def validate_login(self):
        # 1. ดึงข้อมูลจากหน้าจอ (หน้าที่ของ View)
        username = self.username_input.text()
        password = self.password_input.text()

        # 2. ส่งข้อมูลไปให้ Controller ตรวจสอบ (Check Logic)
        # เราเรียกใช้ method 'check_credentials' ที่แก้ไว้ในข้อ 1
        is_valid, message = self.auth_controller.check_credentials(username, password)

        # 3. รับผลลัพธ์มาแสดงผล (หน้าที่ของ View)
        if is_valid:
            QMessageBox.information(self, "Success", message)
            # ยิง Signal บอก Main ว่าผ่านแล้ว
            self.login_success.emit(username)
        else:
            QMessageBox.warning(self, "Warning", message)