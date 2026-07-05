import pandas as pd


class DataValidator:

    def validate(
        self,
        df: pd.DataFrame,
    ):

        if df.empty:
            raise ValueError("DataFrame is empty.")

        if df.isna().sum().sum() > 0:
            raise ValueError("NaN values found.")

        if not (df["high"] >= df["low"]).all():
            raise ValueError("Invalid High/Low values.")

        if not (df["high"] >= df["open"]).all():
            raise ValueError("Invalid Open values.")

        if not (df["high"] >= df["close"]).all():
            raise ValueError("Invalid Close values.")

        if not (df["low"] <= df["open"]).all():
            raise ValueError("Invalid Open values.")

        if not (df["low"] <= df["close"]).all():
            raise ValueError("Invalid Close values.")

        if (df["volume"] < 0).any():
            raise ValueError("Negative volume found.")

        if df["timestamp"].duplicated().any():
            raise ValueError("Duplicate timestamps found.")