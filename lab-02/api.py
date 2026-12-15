from flask import Flask, request, jsonify

app = Flask(__name__)


def caesar(text, key, decrypt=False):
    shift = -key if decrypt else key
    result = ""
    for ch in text:
        if ch.isalpha() and ch.isascii():
            base = ord('A') if ch.isupper() else ord('a')
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            result += ch
    return result


@app.route("/api/caesar/encrypt", methods=["POST"])
def caesar_encrypt():
    data = request.json
    key = int(data["key"])
    return jsonify({"encrypted_message": caesar(data["plain_text"], key)})


@app.route("/api/caesar/decrypt", methods=["POST"])
def caesar_decrypt():
    data = request.json
    key = int(data["key"])
    return jsonify({"decrypted_message": caesar(data["cipher_text"], key, decrypt=True)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
