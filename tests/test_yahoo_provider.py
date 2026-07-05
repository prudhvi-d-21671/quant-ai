from src.data.providers.yahoo import YahooProvider


def test_download():

    provider = YahooProvider()

    df = provider.download(
        "AAPL",
        "2024-01-01",
        "2024-02-01"
    )

    assert not df.empty