import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.rsa import Ui_MainWindow
import requests


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_gen_keys.clicked.connect(self.call_api_gen_keys)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)
        self.ui.btn_sign.clicked.connect(self.call_api_sign)
        self.ui.btn_verify.clicked.connect(self.call_api_verify)

    def show_message(self, text, icon=QMessageBox.Information):
        msg = QMessageBox()
        msg.setIcon(icon)
        msg.setText(text)
        msg.exec_()

    def post(self, url, payload):
        """Gửi POST, trả về dict JSON hoặc None nếu lỗi (đã hiện thông báo)."""
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                return response.json()
            self.show_message("Error while calling API: %s" % response.text, QMessageBox.Warning)
        except requests.exceptions.RequestException as e:
            self.show_message("Cannot connect to API: %s" % e, QMessageBox.Critical)
        return None

    def get(self, url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            self.show_message("Error while calling API: %s" % response.text, QMessageBox.Warning)
        except requests.exceptions.RequestException as e:
            self.show_message("Cannot connect to API: %s" % e, QMessageBox.Critical)
        return None

    def call_api_gen_keys(self):
        data = self.get("http://127.0.0.1:5000/api/rsa/generate_keys")
        if data:
            self.show_message(data["message"])

    def call_api_encrypt(self):
        payload = {
            "message": self.ui.txt_plain_text.toPlainText(),
            "key_type": "public"
        }
        data = self.post("http://127.0.0.1:5000/api/rsa/encrypt", payload)
        if data:
            self.ui.txt_cipher_text.setText(data["encrypted_message"])
            self.show_message("Encrypted Successfully")

    def call_api_decrypt(self):
        payload = {
            "ciphertext": self.ui.txt_cipher_text.toPlainText(),
            "key_type": "private"
        }
        data = self.post("http://127.0.0.1:5000/api/rsa/decrypt", payload)
        if data:
            self.ui.txt_plain_text.setText(data["decrypted_message"])
            self.show_message("Decrypted Successfully")

    def call_api_sign(self):
        payload = {"message": self.ui.txt_info.toPlainText()}
        data = self.post("http://127.0.0.1:5000/api/rsa/sign", payload)
        if data:
            self.ui.txt_sign.setText(data["signature"])
            self.show_message("Signed Successfully")

    def call_api_verify(self):
        payload = {
            "message": self.ui.txt_info.toPlainText(),
            "signature": self.ui.txt_sign.toPlainText()
        }
        data = self.post("http://127.0.0.1:5000/api/rsa/verify", payload)
        if data:
            self.show_message("Verified Successfully" if data["is_verified"] else "Verified Fail")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
