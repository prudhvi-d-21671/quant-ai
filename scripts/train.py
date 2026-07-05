import sys
from pathlib import Path

# -----------------------------
# Add project root to Python path
# -----------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# -----------------------------
# Imports
# -----------------------------
from sklearn.model_selection import train_test_split

from src.dataset.store import DatasetStore
from src.models.registry import ModelRegistry
from src.models.xgboost_model import XGBoostModel


def main():

    symbol = "AAPL"

    dataset_store = DatasetStore()

    registry = ModelRegistry()

    model = XGBoostModel()

    df = dataset_store.load(symbol)

    X = df.drop(columns=["label"])

    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        shuffle=False,
    )

    model.train(
        X_train,
        y_train,
    )

    metrics = model.evaluate(
        X_test,
        y_test,
    )

    print(metrics)

    registry.save(
        model=model.model,
        metrics=metrics,
        config={
            "symbol": symbol,
            "algorithm": "XGBoost",
            "train_size": len(X_train),
            "test_size": len(X_test),
        },
    )


if __name__ == "__main__":
    main()