import os
import ecdsa

KEYS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'keys')
os.makedirs(KEYS_DIR, exist_ok=True)
PRIVATE_PATH = os.path.join(KEYS_DIR, 'privateKey.pem')
PUBLIC_PATH = os.path.join(KEYS_DIR, 'publicKey.pem')


class ECCCipher:
    def __init__(self):
        pass

    def generate_keys(self):
        sk = ecdsa.SigningKey.generate()   # Khóa riêng tư
        vk = sk.get_verifying_key()        # Khóa công khai suy ra từ khóa riêng tư

        with open(PRIVATE_PATH, 'wb') as p:
            p.write(sk.to_pem())
        with open(PUBLIC_PATH, 'wb') as p:
            p.write(vk.to_pem())

    def load_keys(self):
        with open(PRIVATE_PATH, 'rb') as p:
            sk = ecdsa.SigningKey.from_pem(p.read())
        with open(PUBLIC_PATH, 'rb') as p:
            vk = ecdsa.VerifyingKey.from_pem(p.read())
        return sk, vk

    def sign(self, message, key):
        # Ký dữ liệu bằng khóa riêng tư
        return key.sign(message.encode('utf-8'))

    def verify(self, message, signature, key):
        try:
            return key.verify(signature, message.encode('utf-8'))
        except ecdsa.BadSignatureError:
            return False
