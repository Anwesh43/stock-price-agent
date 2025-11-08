from stock_price_service import StockPriceService
import time
sps = StockPriceService()

print("Print Prices")
time.sleep(1)
print(sps.getAllPrices())
time.sleep(1)
print("Print tickers")
time.sleep(1)
print(sps.getTickerV2("ZECRLUSD"))
