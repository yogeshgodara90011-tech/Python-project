from flask import Flask, render_template, jsonify
import time

app = Flask(__name__)

last_request_time = 0
COOLDOWN = 60

@app.route("/")
def home():
    return render_template("index.html")  # connects to HTML

@app.route("/request_otp")
def request_otp():
    global last_request_time
    current_time = time.time()

    if current_time - last_request_time < COOLDOWN:
        remaining = int(COOLDOWN - (current_time - last_request_time))
        return jsonify({"status": "wait", "remaining": remaining})

    last_request_time = current_time
    return jsonify({"status": "sent", "remaining": COOLDOWN})

if __name__ == "__main__":
    app.run(debug=True)
