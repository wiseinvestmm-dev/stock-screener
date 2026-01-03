from sqlalchemy import Column, Integer, String, Float
from database import Base

class Stock(Base):
    __tablename__ = "stocks"
    id = Column(Integer, primary_key=True)
    symbol = Column(String, unique=True)
    name = Column(String)
    sector = Column(String)
    market_cap = Column(Float)

class Ratios(Base):
    __tablename__ = "ratios"
    id = Column(Integer, primary_key=True)
    symbol = Column(String)
    pe = Column(Float)
    roe = Column(Float)
    debt_equity = Column(Float)
