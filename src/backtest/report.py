import pandas as pd


class BacktestReport:

    def generate(
        self,
        trades,
    ):

        if len(trades) == 0:

            print("No trades generated.")

            return

        df = pd.DataFrame(trades)

        total = len(df)

        winners = len(
            df[df.pnl > 0]
        )

        losers = len(
            df[df.pnl <= 0]
        )

        win_rate = (
            winners / total
        ) * 100

        avg_profit = df.pnl.mean()

        total_profit = df.pnl.sum()

        print()

        print("=" * 60)

        print("Trades :", total)

        print("Winners :", winners)

        print("Losers :", losers)

        print("Win Rate :", round(win_rate,2))

        print("Average Profit :", round(avg_profit,2))

        print("Total Profit :", round(total_profit,2))

        print("=" * 60)