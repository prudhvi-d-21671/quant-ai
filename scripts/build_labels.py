import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.features.store import FeatureStore
from src.labels.engine import LabelEngine
from src.labels.store import LabelStore


def main():

    symbol = "AAPL"

    feature_store = FeatureStore()

    label_engine = LabelEngine()

    label_store = LabelStore()

    print("Loading features...")
    df = feature_store.load(symbol)

    print("Generating labels...")
    df = label_engine.create_trade_labels(
        df=df,
        horizon=15,
        take_profit=0.05,
        stop_loss=0.03,
    )

    print("Saving labels...")
    label_store.save(
        symbol,
        df,
    )

    print("Labels saved successfully!")


if __name__ == "__main__":
    main()