from fastapi import FastAPI
from screener import run_screener

app = FastAPI(title="Stock Screener API")

@app.post("/screener")
def screener(filters: dict):
    return run_screener(filters)
