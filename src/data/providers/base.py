from abc import ABC, abstractmethod
import pandas as pd


class BaseMarketProvider(ABC):

    @abstractmethod
    def download(
        self,
        symbol: str,
        start: str,
        end: str,
        interval: str = "1d"
    ) -> pd.DataFrame:
        pass


    @abstractmethod
    def validate_symbol(
        self,
        symbol: str
    ) -> bool:
        pass