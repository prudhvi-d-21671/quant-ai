import pandas as pd


class DataNormalizer:

    COLUMN_MAP = {
        "Open": "open",
        "High": "high",
        "Low": "low",
        "Close": "close",
        "Adj Close": "adjusted_close",
        "Volume": "volume",
    }

    def normalize(
        self,
        symbol: str,
        df: pd.DataFrame,
    ) -> pd.DataFrame:

        df = df.copy()

        # ---------------------------------
        # Flatten MultiIndex columns
        # ---------------------------------

        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        # ---------------------------------
        # Rename columns
        # ---------------------------------

        df.rename(
            columns=self.COLUMN_MAP,
            inplace=True,
        )

        # ---------------------------------
        # Some downloads don't have Adj Close
        # ---------------------------------

        if "adjusted_close" not in df.columns:
            df["adjusted_close"] = df["close"]

        # ---------------------------------
        # Convert index to column
        # ---------------------------------

        df.index.name = "timestamp"

        df.reset_index(inplace=True)

        # ---------------------------------
        # Add symbol
        # ---------------------------------

        df["symbol"] = symbol

        # ---------------------------------
        # Keep only required columns
        # ---------------------------------

        return df[
            [
                "symbol",
                "timestamp",
                "open",
                "high",
                "low",
                "close",
                "adjusted_close",
                "volume",
            ]
        ]