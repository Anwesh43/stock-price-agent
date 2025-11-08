from services.http_client import BaseHttpClient


def observeTool(name: str, description: str):
    f"""{description}"""

    def mainWrapper(fn):
        def wrapper(*args, **kargs):
            print(f"Tool call started {name}")
            data = fn(*args, **kargs)
            print(f"Tool call ended", {name})
            f"""{description}"""
            return data
        return wrapper
    return mainWrapper


class StockPriceService:
    def __init__(self):
        self.client = BaseHttpClient("https://api.gemini.com")

    @observeTool(name="getAllPrices", description="Fetch all prices")
    def getAllPrices(self):
        return self.client.getCall("/v1/pricefeed")

    @observeTool(name="getTickerV2", description="Fetch ticker information")
    def getTickerV2(self, symbol: str):
        return self.client.getCall(f"/v2/ticker/{symbol}")
