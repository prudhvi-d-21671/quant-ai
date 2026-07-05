import pandas as pd


class DatasetBuilder:

    DROP_COLUMNS = [
        "timestamp",
        "symbol",
    ]

    def build(
        self,
        df: pd.DataFrame,
    ) -> pd.DataFrame:

        dataset = df.copy()

        dataset = dataset.dropna()

        dataset = dataset.drop(
            columns=self.DROP_COLUMNS,
            errors="ignore",
        )

        return dataset