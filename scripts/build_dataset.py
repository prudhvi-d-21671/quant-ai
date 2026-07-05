from src.labels.store import LabelStore
from src.dataset.builder import DatasetBuilder
from src.dataset.store import DatasetStore


def main():

    symbol = "AAPL"

    label_store = LabelStore()

    dataset_store = DatasetStore()

    builder = DatasetBuilder()

    df = label_store.load(symbol)

    dataset = builder.build(df)

    dataset_store.save(
        symbol,
        dataset,
    )

    print(dataset.head())

    print()

    print(dataset.shape)

    print()

    print("Dataset created successfully.")


if __name__ == "__main__":
    main()