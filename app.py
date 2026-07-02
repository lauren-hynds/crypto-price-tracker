from flask import Flask, render_template, jsonify
import requests

GBP_RATE = 0.79

app = Flask(__name__)

COINS = {
    "BTC": {"symbol": "BTC", "binance_symbol": "BTCUSDT"},
    "ETH": {"symbol": "ETH", "binance_symbol": "ETHUSDT"},
    "BNB": {"symbol": "BNB", "binance_symbol": "BNBUSDT"}
}

LAST_PRICES = {k: {"gbp": 0} for k in COINS}

def get_gbp_rate():
    global GBP_RATE
    try:
        r = requests.get("https://api.exchangerate.host/latest?base=USD&symbols=GBP",timeout=5)
        data = r.json()
        GBP_RATE = float(data["rates"]["GBP"])
    except:
        pass
    return GBP_RATE


def fetch_prices():
    global LAST_PRICES
    gbp_rate = get_gbp_rate()
    new_prices = {}
    for k, v in COINS.items():
        #url = f"https://api.binance.com/v3/ticker/price?symbol={v['binance_symbol']}"
        url = f"https://data-api.binance.vision/api/v3/ticker/price?symbol={v['binance_symbol']}"
        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            data = response.json()
            
            usdt_price = float(data["price"])
            gbp_price = usdt_price * gbp_rate

            new_prices[k] = {"gbp": round(gbp_price, 2)}
        except Exception as e:
            print(f"Error fetching {k}: {e}")
            new_prices[k] = LAST_PRICES.get(k, {"gbp": 0})
    
    LAST_PRICES = new_prices
    return LAST_PRICES
    
@app.route("/")
def home():
    return render_template("index.html", coins=COINS)

@app.route("/prices")
def prices_api():
    return jsonify(fetch_prices())

if __name__ == "__main__":
    app.run(debug=True)