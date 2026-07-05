from pathlib import Path

import pandas as pd


class ParquetStorage:

    def __init__(
        self,
        root: Path,
    ):
        self.root = root
        self.root.mkdir(
            parents=True,
            exist_ok=True,
        )

    def save(
        self,
        symbol: str,
        df: pd.DataFrame,
    ):

        path = self.root / f"{symbol}.parquet"

        df.to_parquet(
            path,
            index=False,
        )

    def load(
        self,
        symbol: str,
    ) -> pd.DataFrame:

        path = self.root / f"{symbol}.parquet"

        return pd.read_parquet(path)