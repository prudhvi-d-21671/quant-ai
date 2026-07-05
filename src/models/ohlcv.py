from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class OHLCV:
    symbol: str
    timestamp: datetime

    open: float
    high: float
    low: float
    close: float
    adjusted_close: float

    volume: int