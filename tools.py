import os
import requests

# ================= STOCK =================
def get_stock_price(symbol: str):
    api_key = os.getenv("ALPHA_VANTAGE_API_KEY")

    url = "https://www.alphavantage.co/query"
    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": symbol,
        "apikey": api_key
    }

    data = requests.get(url, params=params).json()

    try:
        price = data["Global Quote"]["05. price"]
        return f"{symbol} stock price is ${price}"
    except:
        return "Stock data not available"


# ================= CRYPTO =================
def get_crypto_price(coin: str):
    url = "https://api.coingecko.com/api/v3/simple/price"

    res = requests.get(url, params={
        "ids": coin,
        "vs_currencies": "usd"
    }).json()

    if coin in res:
        return f"{coin} price is ${res[coin]['usd']}"
    return "Crypto not found"


# ================= FX =================
def convert_currency(amount: float, from_currency: str, to_currency: str):
    api_key = os.getenv("EXCHANGE_API_KEY")

    url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/{from_currency}"
    res = requests.get(url).json()

    rate = res["conversion_rates"][to_currency]
    return f"{amount} {from_currency} = {amount * rate} {to_currency}"