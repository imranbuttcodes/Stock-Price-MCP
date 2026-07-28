from fastmcp import FastMCP
import os
import requests

mcp = FastMCP(name="Stock Price MCP")

@mcp.tool
def get_stock_price(symbol: str) -> dict:
    """
    Fetch latest stock price for a given symbol (e.g. 'AAPL', 'TSLA') 
    using Alpha Vantage with API key in the URL.
    """
    url = f"https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={symbol}&apikey={os.getenv('ALPHA_VANTAGE_API_KEY')}"
    r = requests.get(url)
    return r.json()



if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
