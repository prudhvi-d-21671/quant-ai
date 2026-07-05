import pandas as pd


class LabelEngine:

    def create_trade_labels(
        self,
        df: pd.DataFrame,
        horizon: int = 15,
        take_profit: float = 0.05,
        stop_loss: float = 0.03,
    ) -> pd.DataFrame:

        df = df.copy()

        labels = []

        future_returns = []

        days_to_target = []

        for i in range(len(df)):

            if i + horizon >= len(df):

                labels.append(None)
                future_returns.append(None)
                days_to_target.append(None)

                continue

            current_price = df.iloc[i]["close"]

            future = df.iloc[i + 1 : i + horizon + 1]

            label = 0
            max_return = -999
            target_day = horizon

            for day, (_, row) in enumerate(future.iterrows(), start=1):

                high_return = (
                    row["high"] - current_price
                ) / current_price

                low_return = (
                    row["low"] - current_price
                ) / current_price

                max_return = max(
                    max_return,
                    high_return,
                )

                if high_return >= take_profit:

                    label = 1
                    target_day = day
                    break

                if low_return <= -stop_loss:

                    label = 0
                    target_day = day
                    break

            labels.append(label)
            future_returns.append(max_return)
            days_to_target.append(target_day)

        df["future_return"] = future_returns

        df["days_to_target"] = days_to_target

        df["label"] = labels

        return df