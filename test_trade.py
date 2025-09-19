import os
from dotenv import load_dotenv
import alpaca_trade_api as tradeapi

load_dotenv()

API_KEY = os.getenv("APCA_API_KEY_ID")
API_SECRET = os.getenv("APCA_API_SECRET_KEY")
BASE_URL = os.getenv("APCA_API_BASE_URL")

api = tradeapi.REST(API_KEY, API_SECRET, BASE_URL, api_version="v2")

# Submit a test order (Market Buy)
order = api.submit_order(
    symbol="AAPL",   # stock ticker
    qty=1,           # number of shares
    side="buy",      # buy or sell
    type="market",   # market = buy immediately at available price
    time_in_force="gtc"  # Good 'Til Cancelled
)

print("Order submitted:", order)

positions = api.list_positions()
for p in positions:
    print(f"{p.symbol}: {p.qty} shares at ${p.avg_entry_price}")