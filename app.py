import os
from io import BytesIO
from flask import Flask, render_template, send_file, abort
import qrcode

app = Flask(__name__)

MENU = [
    {"name": "Nutella Cheesecake", "description": "Creamy cheesecake with a rich Nutella finish.", "price": 120, "image": "nutella.jpg"},
    {"name": "Biscoff Cheesecake", "description": "Smooth cheesecake with delicious Biscoff flavour.", "price": 120, "image": "biscoff.jpg"},
    {"name": "Chocolate Overload", "description": "A rich, chocolate-packed treat.", "price": 100, "image": "chocolate.jpg"},
]

@app.route("/")
def home():
    return render_template("index.html", menu=MENU)

@app.route("/qr")
def qr_code():
    # Set PUBLIC_URL after deploying, e.g. https://your-stall.onrender.com
    public_url = os.environ.get("PUBLIC_URL", "").strip().rstrip("/")
    if not public_url:
        abort(503, description="Set the PUBLIC_URL environment variable to your live website address.")
    image = qrcode.make(public_url)
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    buffer.seek(0)
    return send_file(buffer, mimetype="image/png", download_name="stall-menu-qr.png")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
