from pathlib import Path

import duckdb
import pandas as pd


class MarketDatabase:

    def __init__(self, db_path: Path):

        self.connection = duckdb.connect(str(db_path))

    def register_symbol(
        self,
        symbol: str,
        parquet_path: Path,
    ):

        self.connection.execute(
            f"""
            CREATE OR REPLACE VIEW {symbol} AS
            SELECT *
            FROM read_parquet('{parquet_path}')
            """
        )

    def query(
        self,
        sql: str,
    ) -> pd.DataFrame:

        return self.connection.execute(sql).df()

    def close(self):

        self.connection.close()