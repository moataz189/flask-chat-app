from flask import Flask, render_template
import os

app = Flask(__name__)



# Implemented by Moataz
@app.route("/")
def home():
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

if __name__ == "__main__":
    app.run(debug=True)



