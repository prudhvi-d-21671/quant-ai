import yfinance as yf
import pandas as pd

from .base import BaseMarketProvider


class YahooProvider(BaseMarketProvider):

    def validate_symbol(self, symbol: str) -> bool:
        return len(symbol.strip()) > 0

    def download(
        self,
        symbol: str,
        start: str,
        end: str,
        interval: str = "1d"
    ) -> pd.DataFrame:

        df = yf.download(
            symbol,
            start=start,
            end=end,
            interval=interval,
            auto_adjust=False,
            progress=False
        )

        return df