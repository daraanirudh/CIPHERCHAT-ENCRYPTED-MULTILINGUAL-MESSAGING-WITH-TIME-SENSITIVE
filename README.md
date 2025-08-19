# CIPHERCHAT-ENCRYPTED-MULTILINGUAL-MESSAGING-WITH-TIME-SENSITIVE

# 🔐 SecureText (CipherChat)

A Flask-based web application for **secure multilingual communication**.  
Users can **login, encrypt/decrypt messages**, and translate them across multiple languages.

---

## 🚀 Features
- User **Login/Authentication**
- **Encryption & Decryption** of text messages
- **Time-limited message display** for extra security
- **Multilingual translation** (English, Hindi, Telugu, etc.)
- Simple and responsive **UI with background images**

---

## 🛠️ Tech Stack
- **Backend:** Python, Flask  
- **Frontend:** HTML, CSS, Jinja2 templates  
- **Database:** SQLite (default, can be changed)  
- **Translation:** [`googletrans`](https://pypi.org/project/googletrans/) or [`deep-translator`](https://pypi.org/project/deep-translator/)  
- **Encryption:** Python built-in libraries (or `cryptography` if extended)  

---

## 📂 Project Structure
team24/
│── main.py
│── requirements.txt
│── README.md
│── templates/
│     ├── login.html
│     └── index.html


python -m venv venv
source venv/bin/activate    # On Linux/Mac
venv\Scripts\activate       # On Windows

3️⃣ Install dependencies
pip install -r requirements.txt


⚠️ If you face issues with googletrans, switch to deep-translator.

4️⃣ Run the app
python main.py


Then open in browser:

http://127.0.0.1:5000/

📖 Usage

Go to the Login page (/login).

On successful login, you’ll be redirected to the Home page (/index).

Enter text → Encrypt / Decrypt / Translate.

Messages will disappear after a set time for security.


