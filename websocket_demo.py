from alpaca.data.live import StockDataStream
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("APCA_API_KEY_ID")
API_SECRET = os.getenv("APCA_API_SECRET_KEY")

# Create WebSocket stream (no base_url here)
stream = StockDataStream(API_KEY, API_SECRET)

# Callback for handling trades
async def handle_trade(trade):
    print(f"Trade update: {trade}")

# Subscribe to live AAPL trades
stream.subscribe_trades(handle_trade, "AAPL")

# Run event loop
stream.run()