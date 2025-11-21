from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout, QCheckBox, QPushButton

class SettingsWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()

        title = QLabel("⚙️ System Settings")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #333; margin: 0 0 20px 0;")

        layout.addWidget(title)
        # layout.addSpacing(20)
        layout.addStretch() # ดันทุกอย่างขึ้นบน

        self.setLayout(layout)