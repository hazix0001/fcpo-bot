from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# === Gantikan dengan token dan chat_id awak ===
TELEGRAM_TOKEN ="8464022456:AAFtmAx03hfFMEvv1rJOyVxqFy1MJtddOvI"
CHAT_ID ="6781243930"  # chat_id awak

def send_telegram_message(message):
    """Hantar mesej ke Telegram"""
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, data=data)

@app.route('/')
def home():
    return "Bot FCPO Haziq sedang berjalan 🟢"

@app.route('/send_signal', methods=['GET', 'POST'])
def send_signal():
    if request.method == 'POST':
        data = request.get_json()
        message = data.get("message", "Signal tanpa mesej.")
    else:
        message = request.args.get("message", "Signal tanpa mesej.")
    
    send_telegram_message(message)
    return jsonify({"status": "success", "message": message})

print("Semua route Flask yang dibaca:", app.url_map)

import os

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True)


