from langchain.tools import Tool
from tools import get_stock_price, get_crypto_price, convert_currency

stock_tool = Tool(
    name="StockPrice",
    func=get_stock_price,
    description="Get stock price given a ticker symbol"
)

crypto_tool = Tool(
    name="CryptoPrice",
    func=get_crypto_price,
    description="Get crypto price in USD"
)

fx_tool = Tool(
    name="CurrencyConverter",
    func=convert_currency,
    description="Convert currency between two currencies"
)

tools = [stock_tool, crypto_tool, fx_tool]