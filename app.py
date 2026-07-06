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
        url = f"https://data-api.binance.vision/api/v3/ticker/24hr?symbol={v['binance_symbol']}"
        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            data = response.json()
            
            last_price = float(data["lastPrice"])
            change_pct = float(data["priceChangePercent"])

            new_prices[k] = {
                "gbp": round(last_price * gbp_rate, 2),
                "change": round(change_pct, 2)
                }
        except Exception as e:
            print(f"Error fetching {k}: {e}")
            new_prices[k] = LAST_PRICES.get(k, {"gbp": 0})
    
    LAST_PRICES = new_prices
    return LAST_PRICES
    
def fetch_coingecko():
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": "bitcoin,ethereum,binancecoin",
        "vs_currencies": "gbp",
        "include_24hr_change": "true"
    }

    r = requests.get(url, params=params, timeout=5)
    data = r.json()

    return {
        "BTC": {
            "gbp": data["bitcoin"]["gbp"],
            "change": data["bitcoin"]["gbp_24h_change"]
        },
        "ETH": {
            "gbp": data["ethereum"]["gbp"],
            "change": data["ethereum"]["gbp_24h_change"]
        },
        "BNB": {
            "gbp": data["binancecoin"]["gbp"],
            "change": data["binancecoin"]["gbp_24h_change"]
        }
    }

@app.route("/")
def home():
    return render_template("index.html", coins=COINS)

@app.route("/prices")
def prices_api():
    try:
        return jsonify(fetch_prices())
    except:
        return fetch_coingecko()


if __name__ == "__main__":
    app.run(debug=True)