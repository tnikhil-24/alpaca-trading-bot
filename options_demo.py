import os
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from dotenv import load_dotenv

from alpaca.trading.client import TradingClient
from alpaca.trading.requests import GetOptionContractsRequest, MarketOrderRequest
from alpaca.trading.enums import AssetStatus, ExerciseStyle, ContractType, OrderSide, OrderType, TimeInForce

# 1. Load environment
load_dotenv()
API_KEY = os.getenv("APCA_API_KEY_ID")
API_SECRET = os.getenv("APCA_API_SECRET_KEY")

# 2. Setup trading client (paper=True for demo)
trade_client = TradingClient(api_key=API_KEY, secret_key=API_SECRET, paper=True)

# 3. Helper to pick an option contract
def get_option_contract(symbol: str, contract_type: ContractType):
    now = datetime.now(tz=ZoneInfo("America/New_York"))
    day7 = now + timedelta(days=7)
    day30 = now + timedelta(days=30)

    req = GetOptionContractsRequest(
        underlying_symbol=[symbol],
        status=AssetStatus.ACTIVE,
        expiration_date_gte=day7.date(),
        expiration_date_lte=day30.date(),
        type=contract_type,
        style=ExerciseStyle.AMERICAN,
        limit=1  # just grab the first
    )

    res = trade_client.get_option_contracts(req)
    return res.option_contracts[0] if res.option_contracts else None


# 4. Get a CALL and a PUT for SPY
call_contract = get_option_contract("SPY", ContractType.CALL)
put_contract = get_option_contract("SPY", ContractType.PUT)

print("Selected Call:", call_contract.symbol if call_contract else "None found")
print("Selected Put :", put_contract.symbol if put_contract else "None found")

# 5. Place a Call buy order
if call_contract:
    call_order = MarketOrderRequest(
        symbol=call_contract.symbol,
        qty=1,
        side=OrderSide.BUY,
        type=OrderType.MARKET,
        time_in_force=TimeInForce.DAY,
    )
    call_res = trade_client.submit_order(call_order)
    print("Call Order Submitted:", call_res)

# 6. Place a Put buy order
if put_contract:
    put_order = MarketOrderRequest(
        symbol=put_contract.symbol,
        qty=1,
        side=OrderSide.BUY,
        type=OrderType.MARKET,
        time_in_force=TimeInForce.DAY,
    )
    put_res = trade_client.submit_order(put_order)
    print("Put Order Submitted:", put_res)
