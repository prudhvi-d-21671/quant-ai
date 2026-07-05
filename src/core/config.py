from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    project_name: str = "QuantAI"

    data_dir: Path = Path("data")
    raw_dir: Path = data_dir / "raw"
    processed_dir: Path = data_dir / "processed"

    database: Path = data_dir / "market.duckdb"

    start_date: str = "2005-01-01"

    end_date: str = "today"

    batch_size: int = 100

    retry_count: int = 3

    retry_delay: int = 5

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()