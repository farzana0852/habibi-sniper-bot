from flask import Flask, request
import requests

app = Flask(__name__)

# ==========================================
# TELEGRAM BOT & MARKET CHAT CONFIGURATION
# ==========================================
TELEGRAM_BOT_TOKEN = "AAP_KA_BOT_TOKEN_YAHAN_AAYEGA"

# Aap chahein toh sabhi markets ke liye aik hi chat ID de dein, 
# ya har market ke liye alag alag Telegram Groups/Channels ki IDs rakh lein:
MARKET_CHAT_IDS = {
    "BINGX": "@bingx_usdt_p_channel",       # BingX Perpetuals ke liye
    "STOCKS": "@stocks_trading_channel",      # Stocks ke liye
    "INDICES": "@indices_trading_channel",    # Indices ke liye
    "COMMODITIES": "@commodities_channel",    # Commodities ke liye
    "DEX": "@dex_signals_channel",            # DEX tokens ke liye
    "DEFAULT": "DEFAULT_CHAT_ID_YAHAN"        # Agar koi aur ho
}

@app.route('/', methods=['GET'])
def home():
    return "Habibi Multi-Market Webhook Server is Alive and Running!", 200

@app.route('/webhook', methods=['POST'])
def webhook():
    try:
        data = request.get_json()
        if not data:
            return "No JSON received", 400

        # TradingView alert se market type aur ticker nikalna
        market = data.get('market', 'BINGX').upper()  # BINGX, STOCKS, INDICES, COMMODITIES, DEX
        ticker = data.get('ticker', 'UNKNOWN')
        message_text = data.get('text', 'Habibi Sniper Signal Triggered!')

        # Market ke mutabiq Header aur Target Chat ID decide karna
        if market == "BINGX":
            header = f"🚀 <b>[BINGX USDT.P PERPETUALS — {ticker}]</b>\n"
            target_chat = MARKET_CHAT_IDS["BINGX"]
        elif market == "STOCKS":
            header = f"📈 <b>[STOCKS MARKET SIGNAL — {ticker}]</b>\n"
            target_chat = MARKET_CHAT_IDS["STOCKS"]
        elif market == "INDICES":
            header = f"📊 <b>[INDICES SIGNAL — {ticker}]</b>\n"
            target_chat = MARKET_CHAT_IDS["INDICES"]
        elif market == "COMMODITIES":
            header = f"🥇 <b>[COMMODITIES SIGNAL — {ticker}]</b>\n"
            target_chat = MARKET_CHAT_IDS["COMMODITIES"]
        elif market == "DEX":
            header = f"🌐 <b>[DEX NETWORK SIGNAL — {ticker}]</b>\n"
            target_chat = MARKET_CHAT_IDS["DEX"]
        else:
            header = f"⚡ <b>[HABIBI MASTER SIGNAL — {ticker}]</b>\n"
            target_chat = MARKET_CHAT_IDS["DEFAULT"]

        final_message = header + "\n" + message_text

        # Telegram par message bhejna
        success = send_to_telegram(target_chat, final_message)

        if success:
            return f"Webhook processed successfully for [{market}] {ticker}", 200
        else:
            return "Failed to send message to Telegram", 500

    except Exception as e:
        print(f"Error: {e}")
        return str(e), 500

def send_to_telegram(chat_id, text):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML"
    }
    response = requests.post(url, json=payload)
    return response.status_code == 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)