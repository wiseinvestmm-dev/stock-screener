import requests
import os
from database import SessionLocal, engine
from models import Base, Stock, Ratios

FMP_API_KEY = os.getenv("FMP_API_KEY")
BASE_URL = "https://financialmodelingprep.com/api/v3"

Base.metadata.create_all(bind=engine)

symbols = ["AAPL", "MSFT", "GOOGL", "AMZN", "META"]

def ingest_symbol(symbol):
    db = SessionLocal()

    profile = requests.get(
        f"{BASE_URL}/profile/{symbol}",
        params={"apikey": FMP_API_KEY}
    ).json()[0]

    ratios = requests.get(
        f"{BASE_URL}/ratios-ttm/{symbol}",
        params={"apikey": FMP_API_KEY}
    ).json()[0]

    stock = Stock(
        symbol=symbol,
        name=profile["companyName"],
        sector=profile["sector"],
        market_cap=profile["mktCap"]
    )

    ratio = Ratios(
        symbol=symbol,
        pe=ratios["peRatioTTM"],
        roe=ratios["returnOnEquityTTM"],
        debt_equity=ratios["debtEquityRatioTTM"]
    )

    db.merge(stock)
    db.merge(ratio)
    db.commit()
    db.close()

for s in symbols:
    ingest_symbol(s)
