# QR Code Generator

A simple Flask web app to generate QR codes from URLs.

## Features
- Enter a URL and generate a QR code.
- View the QR code on the page.
- Download the QR code as a PNG file.

## Local Development
1. Install dependencies: `pip install -r requirements.txt`
2. Run the app: `python qr.py`
3. Open `http://127.0.0.1:5000/`

## Deployment to Render
1. Push this code to a GitHub repository.
2. On Render.com, create a new "Web Service".
3. Connect your GitHub repo.
4. Set build command: `pip install -r requirements.txt`
5. Set start command: `python qr.py`
6. Deploy!

The app will be live at your Render URL.