from pydantic import BaseModel
from services.stock_price_service import StockPriceService
from typing import Dict, List
sps = StockPriceService()


class Stock(BaseModel):
    pair: str
    percentChange24h: str
    price: str
# @observeTool(name="fetchAllTrendingStockPrices", description="Fetch all trending Stock prices")


def fetchAllTrendingStockPrices():
    return sps.getAllPrices()


# @observeTool(name="getSymbolForHighestPrice", description="gets highest price among stocks and returns the symbol")
def getSymbolForHighestPrice(stocks: List[Stock]) -> str:
    print("Getting symbol for highest price from", len(stocks))
    pair = ""
    maxPrice = -1.0
    for stock in stocks:
        if maxPrice < float(stock.price):
            maxPrice = float(stock.price)
            pair = stock.pair
    print("Highest price is", maxPrice)
    return pair


# @observeTool(name="fetchStockInformation", description="Fetch stock information")
def fetchStockInformation(symbol: str):
    return sps.getTickerV2(symbol)
