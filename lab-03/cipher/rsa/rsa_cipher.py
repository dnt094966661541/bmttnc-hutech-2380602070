import os
import rsa

# Dùng đường dẫn tuyệt đối để chạy từ thư mục nào cũng được
KEYS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'keys')
os.makedirs(KEYS_DIR, exist_ok=True)
PRIVATE_PATH = os.path.join(KEYS_DIR, 'privateKey.pem')
PUBLIC_PATH = os.path.join(KEYS_DIR, 'publicKey.pem')


class RSACipher:
    def __init__(self):
        pass

    def generate_keys(self):
        public_key, private_key = rsa.newkeys(1024)
        with open(PRIVATE_PATH, 'wb') as p:
            p.write(private_key.save_pkcs1('PEM'))
        with open(PUBLIC_PATH, 'wb') as p:
            p.write(public_key.save_pkcs1('PEM'))

    def load_keys(self):
        with open(PRIVATE_PATH, 'rb') as p:
            private_key = rsa.PrivateKey.load_pkcs1(p.read())
        with open(PUBLIC_PATH, 'rb') as p:
            public_key = rsa.PublicKey.load_pkcs1(p.read())
        return private_key, public_key

    def encrypt(self, message, key):
        return rsa.encrypt(message.encode('utf-8'), key)

    def decrypt(self, ciphertext, key):
        try:
            return rsa.decrypt(ciphertext, key).decode('utf-8')
        except Exception:
            return "Decryption failed"

    def sign(self, message, key):
        return rsa.sign(message.encode('utf-8'), key, 'SHA-1')

    def verify(self, message, signature, key):
        try:
            rsa.verify(message.encode('utf-8'), signature, key)
            return True
        except rsa.VerificationError:
            return False
