
# Velvet Atelier QR Menu

A mobile-friendly menu website built with Python (Flask).

## Menu included
- Nutella Cheesecake — ₹150
- Biscoff Cheesecake — ₹150
- Chocolate Overload — ₹100

## Run it on your computer
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Run: `python -m venv .venv`
4. Activate the environment:
   - Windows: `.venv\Scripts\activate`
   - Mac/Linux: `source .venv/bin/activate`
5. Install packages: `pip install -r requirements.txt`
6. Start the website: `python app.py`
7. Open `http://127.0.0.1:5000` in your browser.

This local address works only on your computer. Customers scanning a QR code need a public internet address.

## Put it online and make your QR code
1. Create a free account at https://render.com.
2. Create a new **Web Service** and connect/upload this project using a GitHub repository.
3. Render should detect `render.yaml`. Deploy the service.
4. Copy your live website URL, for example `https://your-menu.onrender.com`.
5. In your Render service, open **Environment** and add:
   - Key: `PUBLIC_URL`
   - Value: your exact live website URL
6. Save/redeploy. Open `https://your-live-site/qr` to download the QR code PNG.
7. Print the QR code and place it at your stall. Test it with a phone that is not connected to your computer.

## Change the stall name
Edit `Velvet Atelier` in `templates/index.html` and the page title. You can also change the menu names/prices in `app.py`.
