class AuthController:
    def __init__(self):
        pass

    # ฟังก์ชันนี้รับค่าเข้ามาประมวลผล แล้วส่งคืนผลลัพธ์ (True/False) และข้อความ
    def check_credentials(self, username, password):
        # Check Login Logic (จะต่อ Database หรือ Hardcode ก็ทำตรงนี้)
        if username == "admin" and password == "1234":
            return True, "Login Passed!"
        else:
            return False, "Invalid Username or Password"