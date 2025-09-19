import os
from dotenv import load_dotenv
import alpaca_trade_api as tradeapi

# Load .env
load_dotenv()

API_KEY = os.getenv("APCA_API_KEY_ID")
API_SECRET = os.getenv("APCA_API_SECRET_KEY")
BASE_URL = os.getenv("APCA_API_BASE_URL")

api = tradeapi.REST(API_KEY, API_SECRET, BASE_URL, api_version="v2")

def main():

    print("API_KEY:", API_KEY)
    print("API_SECRET:", API_SECRET)
    print("BASE_URL:", BASE_URL)

    # 1. Account info
    account = api.get_account()
    print("Account status:", account.status)
    print("Cash available:", account.cash)
    print("Buying power:", account.buying_power)

    # 2. Positions
    positions = api.list_positions()
    if positions:
        print("\nCurrent positions:")
        for p in positions:
            print(f"- {p.symbol}: {p.qty} shares at ${p.avg_entry_price}")
    else:
        print("\nNo open positions.")

    # 3. Market data sanity check
    last_trade = api.get_latest_trade("AAPL")
    print("\nLatest AAPL trade price:", last_trade.price)

if __name__ == "__main__":
    main()
