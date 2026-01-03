from database import SessionLocal
from models import Stock, Ratios

def run_screener(filters):
    db = SessionLocal()
    q = db.query(Stock, Ratios).join(Ratios, Stock.symbol == Ratios.symbol)

    if "pe_max" in filters:
        q = q.filter(Ratios.pe <= filters["pe_max"])

    if "roe_min" in filters:
        q = q.filter(Ratios.roe >= filters["roe_min"])

    if "market_cap_min" in filters:
        q = q.filter(Stock.market_cap >= filters["market_cap_min"])

    if "debt_equity_max" in filters:
        q = q.filter(Ratios.debt_equity <= filters["debt_equity_max"])

    results = q.all()
    db.close()

    return [
        {
            "symbol": s.symbol,
            "name": s.name,
            "sector": s.sector,
            "market_cap": s.market_cap,
            "pe": r.pe,
            "roe": r.roe,
            "debt_equity": r.debt_equity
        }
        for s, r in results
    ]
