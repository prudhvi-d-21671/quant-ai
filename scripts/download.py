import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.data.service import MarketDataService


def main():

    service = MarketDataService()

    df = service.download(
        symbol="AAPL",
        start="2015-01-01",
        end="2025-01-01",
    )

    print(df.head())

    print()

    print(df.columns.tolist())

    print()

    print("Download successful.")


if __name__ == "__main__":
    main()