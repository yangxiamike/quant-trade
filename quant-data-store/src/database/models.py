from dataclasses import dataclass
from datetime import datetime

@dataclass
class KlineData:
    timestamp: int
    open: float
    high: float
    low: float
    close: float
    volume: float
    amount: float