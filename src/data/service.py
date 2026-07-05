from src.core.config import settings

from .providers.yahoo import YahooProvider
from .normalizer import DataNormalizer
from .validation.validator import DataValidator
from .storage.parquet_storage import ParquetStorage
from .storage.database import MarketDatabase


class MarketDataService:

    def __init__(self):

        self.provider = YahooProvider()

        self.normalizer = DataNormalizer()

        self.validator = DataValidator()

        self.storage = ParquetStorage(
            settings.raw_dir
        )

        self.database = MarketDatabase(
            settings.database
        )

    def download(
        self,
        symbol: str,
        start: str,
        end: str,
        interval: str = "1d"
    ):

        # Download from provider
        df = self.provider.download(
            symbol=symbol,
            start=start,
            end=end,
            interval=interval,
        )

        # Normalize column names
        df = self.normalizer.normalize(
            symbol,
            df,
        )

        # Validate data
        self.validator.validate(df)

        # Save parquet
        self.storage.save(
            symbol,
            df,
        )

        # Register parquet in DuckDB
        self.database.register_symbol(
            symbol,
            settings.raw_dir / f"{symbol}.parquet",
        )

        return df