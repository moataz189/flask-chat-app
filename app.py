from flask import Flask, render_template,request     
import os
from datetime import datetime

app = Flask(__name__)



# Implemented by Moataz
@app.route("/")
def home():
    return render_template("index.html")

LOG_DIR = "chat_logs"
os.makedirs(LOG_DIR, exist_ok=True)    

# EFrat Simonovsky
@app.route("/<room>")
def room_page(room):
    return render_template("index.html")



# Implemented by Moataz
LOG_DIR = "chat_logs"
@app.route("/api/chat/<room>", methods=["GET"])
def get_chat(room):
    filepath = os.path.join(LOG_DIR, f"{room}.txt")

    
    if not os.path.exists(filepath):
        return ""

   
    with open(filepath, "r") as f:
        return f.read()
    

 # Efrat Simonovsky   
@app.route("/api/chat/<room>", methods=["POST"])
def post_chat(room):
    username = request.form.get("username")
    message = request.form.get("message") or request.form.get("msg")

    if not username or not message:
        return "Missing username or message", 400

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {username}: {message}\n"

    filepath = os.path.join(LOG_DIR, f"{room}.txt")

    with open(filepath, "a") as f:
        f.write(line)

    return "OK", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)



