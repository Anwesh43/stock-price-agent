from pydantic_ai import Agent
from tools import fetchAllTrendingStockPrices, fetchStockInformation, getSymbolForHighestPrice
from dotenv import load_dotenv
import asyncio

load_dotenv()

SYSTEM_PROMPT = """
You are an expert stock price analysis agent. 
You will find the trending stock prices with fetchAllTrendingStockPrices
You will find the symbol for the highest price with getSymbolForHighestPrice
You will find the information of a stock price with the symbol with fetchStockInformation
"""
app = Agent(model="openai:gpt-5", system_prompt=SYSTEM_PROMPT,
            tools=[fetchAllTrendingStockPrices, getSymbolForHighestPrice, fetchStockInformation])

prompt = "What is the low, high and close price for highest stock"


def synCall(prompt: str):
    result = app.run_sync(prompt)
    print(result)


async def streamCall(prompt: str):
    async with app.run_stream() as result:
        async for message in result.stream_output(delta=True):
            print(message)

asyncio.run(streamCall(prompt=prompt))
