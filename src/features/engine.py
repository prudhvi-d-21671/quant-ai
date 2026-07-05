import numpy as np
import pandas as pd

from ta.momentum import RSIIndicator
from ta.trend import EMAIndicator
from ta.trend import SMAIndicator
from ta.trend import MACD
from ta.volatility import AverageTrueRange
from ta.volatility import BollingerBands


class FeatureEngine:

    def generate(
        self,
        df: pd.DataFrame,
    ) -> pd.DataFrame:

        df = df.copy()

        # -----------------------------
        # Returns
        # -----------------------------

        df["daily_return"] = df["close"].pct_change()

        df["log_return"] = np.log(
            df["close"] / df["close"].shift(1)
        )

        # -----------------------------
        # EMA
        # -----------------------------

        df["ema_10"] = EMAIndicator(
            close=df["close"],
            window=10,
        ).ema_indicator()

        df["ema_20"] = EMAIndicator(
            close=df["close"],
            window=20,
        ).ema_indicator()

        df["ema_50"] = EMAIndicator(
            close=df["close"],
            window=50,
        ).ema_indicator()

        # -----------------------------
        # SMA
        # -----------------------------

        df["sma_20"] = SMAIndicator(
            close=df["close"],
            window=20,
        ).sma_indicator()

        df["sma_50"] = SMAIndicator(
            close=df["close"],
            window=50,
        ).sma_indicator()

        # -----------------------------
        # RSI
        # -----------------------------

        df["rsi"] = RSIIndicator(
            close=df["close"],
            window=14,
        ).rsi()

        # -----------------------------
        # ATR
        # -----------------------------

        df["atr"] = AverageTrueRange(
            high=df["high"],
            low=df["low"],
            close=df["close"],
            window=14,
        ).average_true_range()

        # -----------------------------
        # MACD
        # -----------------------------

        macd = MACD(
            close=df["close"]
        )

        df["macd"] = macd.macd()

        df["macd_signal"] = macd.macd_signal()

        df["macd_histogram"] = macd.macd_diff()

        # -----------------------------
        # Bollinger Bands
        # -----------------------------

        bb = BollingerBands(
            close=df["close"]
        )

        df["bb_upper"] = bb.bollinger_hband()

        df["bb_middle"] = bb.bollinger_mavg()

        df["bb_lower"] = bb.bollinger_lband()

        # -----------------------------
        # Volume Features
        # -----------------------------

        df["volume_ema"] = EMAIndicator(
            close=df["volume"],
            window=20,
        ).ema_indicator()

        df["volume_ratio"] = (
            df["volume"] / df["volume_ema"]
        )

        # -----------------------------
        # Price Features
        # -----------------------------

        df["high_low_pct"] = (
            (df["high"] - df["low"])
            / df["close"]
        )

        df["close_open_pct"] = (
            (df["close"] - df["open"])
            / df["open"]
        )

        return df