import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.signature import Ui_MainWindow
import requests


class MyApp(QMainWindow):
    """Câu 02: ký và xác minh chữ ký RSA + ECC trên cùng một màn hình."""

    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        for algo in ("rsa", "ecc"):
            getattr(self.ui, "btn_gen_keys_" + algo).clicked.connect(lambda _, a=algo: self.gen_keys(a))
            getattr(self.ui, "btn_sign_" + algo).clicked.connect(lambda _, a=algo: self.sign(a))
            getattr(self.ui, "btn_verify_" + algo).clicked.connect(lambda _, a=algo: self.verify(a))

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

    def sign_box(self, algo):
        return getattr(self.ui, "txt_sign_" + algo)

    def gen_keys(self, algo):
        data = self.get("http://127.0.0.1:5000/api/%s/generate_keys" % algo)
        if data:
            self.show_message("%s: %s" % (algo.upper(), data["message"]))

    def sign(self, algo):
        payload = {"message": self.ui.txt_info.toPlainText()}
        data = self.post("http://127.0.0.1:5000/api/%s/sign" % algo, payload)
        if data:
            self.sign_box(algo).setText(data["signature"])
            self.show_message("%s: Signed Successfully" % algo.upper())

    def verify(self, algo):
        payload = {
            "message": self.ui.txt_info.toPlainText(),
            "signature": self.sign_box(algo).toPlainText()
        }
        data = self.post("http://127.0.0.1:5000/api/%s/verify" % algo, payload)
        if data:
            ok = data["is_verified"]
            self.show_message("%s: %s" % (algo.upper(), "Verified Successfully" if ok else "Verified Fail"))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
