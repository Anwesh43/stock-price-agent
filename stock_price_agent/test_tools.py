from tools import fetchStockInformation, fetchAllTrendingStockPrices, getSymbolForHighestPrice
import time

print("All trending stock prices")
time.sleep(1)
print(fetchAllTrendingStockPrices())
time.sleep(1)
print("A ticker information")
time.sleep(1)
print(fetchStockInformation(symbol='ZECRLUSD'))
time.sleep(1)
# print("Highest price")
# print(fetchStockInformation(getSymbolForHighestPrice(fetchAllTrendingStockPrices())))
