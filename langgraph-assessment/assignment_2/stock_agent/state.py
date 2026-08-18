from typing import TypedDict, Optional


class StockState(TypedDict, total=False):
    ticker: str
    data: object

    current_price: float
    sma_10: float
    sma_20: float
    rsi_14: float

    recommendation: str
    report: str

    error: Optional[str]