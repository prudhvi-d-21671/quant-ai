from src.data.service import MarketDataService
from src.features.engine import FeatureEngine
from src.features.store import FeatureStore


def main():

    symbol = "AAPL"

    service = MarketDataService()

    engine = FeatureEngine()

    store = FeatureStore()

    df = service.download(

        symbol,

        "2015-01-01",

        "2025-01-01",

    )

    df = engine.generate(df)

    store.save(

        symbol,

        df,

    )

    print(

        "Saved features."

    )


if __name__ == "__main__":

    main()