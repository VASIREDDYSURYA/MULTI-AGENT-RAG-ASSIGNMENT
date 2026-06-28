from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    OPENAI_API_KEY: str
    GROQ_API_KEY: str

    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    WEATHER_CITY: str = "Mumbai"
    WEATHER_LATITUDE: float = 19.0760
    WEATHER_LONGITUDE: float = 72.8777

    FAISS_INDEX_PATH: str = "data/faiss_index"
    FAQ_CSV_PATH: str = "data/faqs_3_clean.csv"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()