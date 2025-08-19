import base64
import os

from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from flask import Flask, redirect, render_template, request, session, url_for
from googletrans import Translator

app = Flask(__name__)
app.secret_key = "super-secret-key"  # FIXED: set to a fixed string (or use env var)


# --- Hardcoded credentials (for demo) ---
USERNAME = "vmeg"
PASSWORD = "vmeg"

translator = Translator()


# --- Encryption helpers ---
def derive_key(password: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend(),
    )
    return kdf.derive(password.encode())


def encrypt_text(plain_text: str, password: str) -> str:
    salt = os.urandom(16)
    key = derive_key(password, salt)
    iv = os.urandom(16)

    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(plain_text.encode()) + padder.finalize()

    encryptor = cipher.encryptor()
    encrypted_text = encryptor.update(padded_data) + encryptor.finalize()

    return base64.b64encode(salt + iv + encrypted_text).decode()


def decrypt_text(encrypted_text: str, password: str) -> str:
    try:
        encrypted_data = base64.b64decode(encrypted_text)
        salt, iv, ciphertext = encrypted_data[:16], encrypted_data[16:32], encrypted_data[32:]
        key = derive_key(password, salt)

        cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
        decryptor = cipher.decryptor()
        padded_data = decryptor.update(ciphertext) + decryptor.finalize()

        unpadder = padding.PKCS7(128).unpadder()
        plain_text = unpadder.update(padded_data) + unpadder.finalize()
        return plain_text.decode()
    except Exception:
        return "Decryption failed: Invalid input or password."


# --- Routes ---
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == USERNAME and password == PASSWORD:
            session["logged_in"] = True
            return redirect(url_for("secure_text"))
        else:
            error = "Invalid credentials! Please try again."

    return render_template("login.html", error=error)


@app.route("/", methods=["GET", "POST"])
def secure_text():
    if "logged_in" not in session:
        return redirect(url_for("login"))

    result, translated_text, error = None, None, None

    if request.method == "POST":
        text = request.form.get("text")
        password = request.form.get("password")
        operation = request.form.get("operation")
        target_language = request.form.get("target_language", "en")

        if not text or not password:
            error = "Please provide both text and password."
        else:
            if operation == "encrypt":
                result = encrypt_text(text, password)
            elif operation == "decrypt":
                decrypted_text = decrypt_text(text, password)
                if "Decryption failed" not in decrypted_text:
                    translated_text = translator.translate(
                        decrypted_text, dest=target_language
                    ).text
                    result = f"Decrypted Text: {decrypted_text}"
                else:
                    error = decrypted_text

    return render_template("index.html", result=result, translated_text=translated_text, error=error)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
