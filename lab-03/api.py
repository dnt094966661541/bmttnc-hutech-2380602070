from flask import Flask, request, jsonify
from cipher.rsa import RSACipher
from cipher.ecc import ECCCipher
from cipher.classic import (VigenereCipher, RailFenceCipher,
                            PlayfairCipher, TranspositionCipher)

app = Flask(__name__)

# ===================== RSA CIPHER ALGORITHM =====================
rsa_cipher = RSACipher()


@app.route('/api/rsa/generate_keys', methods=['GET'])
def rsa_generate_keys():
    rsa_cipher.generate_keys()
    return jsonify({'message': 'Keys generated successfully'})


@app.route("/api/rsa/encrypt", methods=["POST"])
def rsa_encrypt():
    data = request.json
    message = data['message']
    key_type = data['key_type']
    private_key, public_key = rsa_cipher.load_keys()
    if key_type == 'public':
        key = public_key
    elif key_type == 'private':
        key = private_key
    else:
        return jsonify({'error': 'Invalid key type'}), 400
    encrypted_message = rsa_cipher.encrypt(message, key)
    encrypted_hex = encrypted_message.hex()
    return jsonify({'encrypted_message': encrypted_hex})


@app.route("/api/rsa/decrypt", methods=["POST"])
def rsa_decrypt():
    data = request.json
    ciphertext_hex = data['ciphertext']
    key_type = data['key_type']
    private_key, public_key = rsa_cipher.load_keys()
    if key_type == 'public':
        key = public_key
    elif key_type == 'private':
        key = private_key
    else:
        return jsonify({'error': 'Invalid key type'}), 400
    ciphertext = bytes.fromhex(ciphertext_hex)
    decrypted_message = rsa_cipher.decrypt(ciphertext, key)
    return jsonify({'decrypted_message': decrypted_message})


@app.route('/api/rsa/sign', methods=['POST'])
def rsa_sign_message():
    data = request.json
    message = data['message']
    private_key, _ = rsa_cipher.load_keys()
    signature = rsa_cipher.sign(message, private_key)
    signature_hex = signature.hex()
    return jsonify({'signature': signature_hex})


@app.route('/api/rsa/verify', methods=['POST'])
def rsa_verify_signature():
    data = request.json
    message = data['message']
    signature_hex = data['signature']
    _, public_key = rsa_cipher.load_keys()
    try:
        signature = bytes.fromhex(signature_hex)
    except ValueError:
        return jsonify({'is_verified': False})
    is_verified = rsa_cipher.verify(message, signature, public_key)
    return jsonify({'is_verified': is_verified})


# ===================== ECC CIPHER ALGORITHM =====================
ecc_cipher = ECCCipher()


@app.route('/api/ecc/generate_keys', methods=['GET'])
def ecc_generate_keys():
    ecc_cipher.generate_keys()
    return jsonify({'message': 'Keys generated successfully'})


@app.route('/api/ecc/sign', methods=['POST'])
def ecc_sign_message():
    data = request.json
    message = data['message']
    private_key, _ = ecc_cipher.load_keys()
    signature = ecc_cipher.sign(message, private_key)
    signature_hex = signature.hex()
    return jsonify({'signature': signature_hex})


@app.route('/api/ecc/verify', methods=['POST'])
def ecc_verify_signature():
    data = request.json
    message = data['message']
    signature_hex = data['signature']
    _, public_key = ecc_cipher.load_keys()
    try:
        signature = bytes.fromhex(signature_hex)
    except ValueError:
        return jsonify({'is_verified': False})
    is_verified = ecc_cipher.verify(message, signature, public_key)
    return jsonify({'is_verified': is_verified})


# ===================== CAESAR (giống lab-02, để chạy chung 1 server) =====================
def caesar(text, key, decrypt=False):
    shift = -key if decrypt else key
    out = ""
    for ch in text:
        if ch.isalpha() and ch.isascii():
            base = ord('A') if ch.isupper() else ord('a')
            out += chr((ord(ch) - base + shift) % 26 + base)
        else:
            out += ch
    return out


@app.route("/api/caesar/encrypt", methods=["POST"])
def caesar_encrypt():
    data = request.json
    return jsonify({"encrypted_message": caesar(data["plain_text"], int(data["key"]))})


@app.route("/api/caesar/decrypt", methods=["POST"])
def caesar_decrypt():
    data = request.json
    return jsonify({"decrypted_message": caesar(data["cipher_text"], int(data["key"]), True)})


# ===================== BÀI TẬP MỞ RỘNG - CÂU 01 =====================
CLASSIC = {
    'vigenere': (VigenereCipher(), str),
    'railfence': (RailFenceCipher(), int),
    'playfair': (PlayfairCipher(), str),
    'transposition': (TranspositionCipher(), int),
}


@app.route('/api/<name>/encrypt', methods=['POST'])
def classic_encrypt(name):
    if name not in CLASSIC:
        return jsonify({'error': 'Unknown cipher'}), 404
    cipher, key_type = CLASSIC[name]
    data = request.json
    try:
        result = cipher.encrypt(data['plain_text'], key_type(data['key']))
    except (ValueError, KeyError) as e:
        return jsonify({'error': str(e)}), 400
    return jsonify({'encrypted_message': result})


@app.route('/api/<name>/decrypt', methods=['POST'])
def classic_decrypt(name):
    if name not in CLASSIC:
        return jsonify({'error': 'Unknown cipher'}), 404
    cipher, key_type = CLASSIC[name]
    data = request.json
    try:
        result = cipher.decrypt(data['cipher_text'], key_type(data['key']))
    except (ValueError, KeyError) as e:
        return jsonify({'error': str(e)}), 400
    return jsonify({'decrypted_message': result})


# main function
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
