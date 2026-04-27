import os
import qrcode
from flask import Flask, send_from_directory, render_template_string

# -------------------------
# SETTINGS
# -------------------------
VIDEO_FILE = "sample.mp4" # <-- Put your video file name here
PORT = 5000

# Get your PC local IP automatically
import socket
hostname = socket.gethostname()
LOCAL_IP = socket.gethostbyname(hostname)

# URL that opens the video page
VIDEO_URL = f"http://{LOCAL_IP}:{PORT}/"

# -------------------------
# GENERATE QR CODE
# -------------------------
qr = qrcode.make(VIDEO_URL)
qr.save("video_qr.png")

print("QR Code Generated: video_qr.png")
print("Scan QR to open video")
print("URL:", VIDEO_URL)

# -------------------------
# FLASK APP
# -------------------------
app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string(f"""
    <html>
    <head>
        <title>Video Player</title>
    </head>
    <body style="text-align:center; margin-top:50px;">
        <h2>Video Opened Successfully</h2>
        <video width="80%" controls autoplay>
            <source src="/video" type="video/mp4">
            Your browser does not support video.
        </video>
    </body>
    </html>
    """)

@app.route("/video")
def video():
    return send_from_directory(".", VIDEO_FILE)

# -------------------------
# RUN SERVER
# -------------------------
app.run(host="0.0.0.0", port=PORT)