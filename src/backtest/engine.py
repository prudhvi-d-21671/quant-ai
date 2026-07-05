import pandas as pd


class BacktestEngine:

    def run(
        self,
        df: pd.DataFrame,
        predictions,
        initial_cash: float = 100000,
    ):

        cash = initial_cash

        trades = []

        position = None

        for i in range(len(predictions)):

            price = df.iloc[i]["close"]

            signal = predictions[i]

            # Buy
            if position is None and signal == 1:

                position = {
                    "entry": price,
                    "entry_index": i,
                }

            # Sell
            elif position is not None and signal == 0:

                exit_price = price

                pnl = (
                    exit_price
                    - position["entry"]
                )

                pnl_percent = (
                    pnl
                    / position["entry"]
                ) * 100

                cash += pnl

                trades.append({

                    "entry_index": position["entry_index"],

                    "exit_index": i,

                    "entry_price": position["entry"],

                    "exit_price": exit_price,

                    "pnl": pnl,

                    "pnl_percent": pnl_percent,

                })

                position = None

        return trades