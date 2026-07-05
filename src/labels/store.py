from pathlib import Path

import pandas as pd


class LabelStore:

    def __init__(self):

        self.root = Path(
            "artifacts/labels"
        )

        self.root.mkdir(
            parents=True,
            exist_ok=True,
        )

    def save(

        self,

        symbol,

        df,

    ):

        df.to_parquet(

            self.root / f"{symbol}.parquet",

            index=False,

        )

    def load(

        self,

        symbol,

    ):

        return pd.read_parquet(

            self.root / f"{symbol}.parquet"

        )