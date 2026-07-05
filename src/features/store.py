from pathlib import Path

import pandas as pd


class FeatureStore:

    def __init__(self):

        self.root = Path(
            "artifacts/features"
        )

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

        return pd.read_parquet(

            self.root / f"{symbol}.parquet"

        )