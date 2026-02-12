
# Trading Bot Assignment

## Install
pip install -r requirements.txt

## Run

Market:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

Limit:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000

If API keys are not available, bot runs in MOCK mode automatically.
