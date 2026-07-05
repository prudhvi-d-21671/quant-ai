import json
import pickle
from pathlib import Path
from datetime import datetime


class ModelRegistry:

    def __init__(self):

        self.root = Path("artifacts/models")

        self.root.mkdir(
            parents=True,
            exist_ok=True,
        )

    def save(
        self,
        model,
        metrics: dict,
        config: dict,
        model_name: str = "xgboost",
    ):

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        model_dir = self.root / model_name / timestamp

        model_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        with open(
            model_dir / "model.pkl",
            "wb",
        ) as f:

            pickle.dump(
                model,
                f,
            )

        with open(
            model_dir / "metrics.json",
            "w",
        ) as f:

            json.dump(
                metrics,
                f,
                indent=4,
            )

        with open(
            model_dir / "config.json",
            "w",
        ) as f:

            json.dump(
                config,
                f,
                indent=4,
            )

        print(
            f"Model saved -> {model_dir}"
        )

    def load(
        self,
        model_path: Path,
    ):

        with open(
            model_path / "model.pkl",
            "rb",
        ) as f:

            return pickle.load(f)