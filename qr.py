from flask import Flask, render_template, request, redirect, url_for, send_file
import qrcode
import os

app = Flask(__name__, template_folder='templates', static_folder='static')

@app.route('/')
def home():
    return render_template('qr.html')

@app.route('/generate', methods=['POST'])
def generate():
    url = request.form.get('url')
    if url:
        img = qrcode.make(url)
        img.save(os.path.join(app.static_folder, 'qrcode.png'))
        return render_template('qr.html', qr_generated=True)
    return redirect(url_for('home'))

@app.route('/download')
def download():
    file_path = os.path.join(app.static_folder, 'qrcode.png')
    if os.path.exists(file_path):
        return send_file(file_path, as_attachment=True, download_name='qrcode.png')
    return redirect(url_for('home'))

if __name__ == "__main__":
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)