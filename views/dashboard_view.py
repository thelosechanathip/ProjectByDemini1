from PyQt6.QtWidgets import (QWidget, QLabel, QHBoxLayout, QVBoxLayout, 
                             QPushButton, QStackedWidget)
from PyQt6.QtCore import Qt, pyqtSignal

from views.setting_view import SettingsWidget

class DashboardWidget(QWidget):
    logout_signal = pyqtSignal()

    def __init__(self, username):
        super().__init__()
        self.setWindowTitle(f"ONE STOP MART - Welcome {username}")
        self.resize(1200, 700)
        
        self.username = username
        self.setup_ui()

    def setup_ui(self):
        # 1. Main Layout ใหญ่สุด (แนวนอน: ซ้าย | ขวา)
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0) # ลบขอบขาวรอบนอกสุด
        main_layout.setSpacing(0) # ลบช่องว่างระหว่างซ้ายขวา

        # ---------------------------------------------------
        # ส่วนที่ 1: Sidebar (ด้านซ้าย)
        # ---------------------------------------------------
        self.sidebar = QWidget()
        self.sidebar.setFixedWidth(250) # *** จุดสำคัญ: กำหนดความกว้างคงที่ ***
        self.sidebar.setStyleSheet("""
            QWidget {
                background-color: #2c3e50; 
                color: white;
            }
            QPushButton {
                background-color: transparent;
                text-align: left;
                padding: 15px;
                font-size: 16px;
                border: none;
            }
            QPushButton:hover {
                background-color: #34495e;
                border-left: 5px solid #3498db;
            }
        """)

        # Layout ภายใน Sidebar (แนวตั้ง: เมนูเรียงลงมา)
        sidebar_layout = QVBoxLayout()
        
        # หัวข้อเมนู
        menu_label = QLabel("Main Menu")
        menu_label.setStyleSheet("font-size: 20px; font-weight: bold; padding: 20px;")
        sidebar_layout.addWidget(menu_label)

        # ปุ่มเมนูต่างๆ
        self.btn_home = QPushButton("🏠 Home")
        self.btn_products = QPushButton("📦 Products")
        self.btn_orders = QPushButton("🛒 Orders")
        self.btn_settings = QPushButton("⚙️ Settings")

        self.btn_logout = QPushButton("🚪 Logout")
        self.btn_logout.setStyleSheet("color: #e74c3c; font-weight: bold;")
        
        sidebar_layout.addWidget(self.btn_home)
        sidebar_layout.addWidget(self.btn_products)
        sidebar_layout.addWidget(self.btn_orders)
        sidebar_layout.addWidget(self.btn_settings)
        
        sidebar_layout.addStretch() # ดันทุกอย่างขึ้นไปข้างบน

        sidebar_layout.addWidget(self.btn_logout)
        
        # ใส่ Layout ลงในตัว Widget Sidebar
        self.sidebar.setLayout(sidebar_layout)


        # --- PART 2: CONTENT AREA (เปลี่ยนใหม่หมด) ---
        self.content_area = QWidget()
        self.content_area.setStyleSheet("background-color: #ecf0f1; color: black;") # เพิ่ม color: black กันตัวอักษรหาย
        
        # Layout หลักของฝั่งขวา
        content_layout = QVBoxLayout()
        
        # *** พระเอกของเรา: QStackedWidget ***
        self.stack = QStackedWidget()

        # >> หน้าที่ 1: Home Page (สร้างแบบเดิมใส่เข้าไป)
        self.home_page = QWidget()
        home_layout = QVBoxLayout()
        header = QLabel(f"Welcome back, <b>{self.username}</b>")
        header.setStyleSheet("font-size: 24px; color: #2c3e50;")
        header.setAlignment(Qt.AlignmentFlag.AlignTop)
        home_layout.addWidget(header)
        home_layout.addStretch()
        self.home_page.setLayout(home_layout)
        
        # >> หน้าที่ 2: Settings Page (เรียกจากไฟล์อื่น)
        self.settings_page = SettingsWidget()

        # >> ยัดทั้ง 2 หน้าใส่กองไพ่ (Stack)
        self.stack.addWidget(self.home_page)      # Index 0
        self.stack.addWidget(self.settings_page)  # Index 1

        # นำ Stack ไปวางใน Layout ฝั่งขวา
        content_layout.addWidget(self.stack)
        self.content_area.setLayout(content_layout)

        # --- PART 3: เชื่อมปุ่ม (Wiring) ---
        # กด Home -> เปิด Index 0
        self.btn_home.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        
        # กด Settings -> เปิด Index 1
        self.btn_settings.clicked.connect(lambda: self.stack.setCurrentIndex(1))

        self.btn_logout.clicked.connect(self.logout_signal.emit)

        # --- PART 4: รวมร่าง ---
        main_layout.addWidget(self.sidebar)
        main_layout.addWidget(self.content_area)
        self.setLayout(main_layout)