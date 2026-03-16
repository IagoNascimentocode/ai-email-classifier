import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    APP_NAME: str = "Email AI Classifier"
    OPENAI_API_KEY: str | None = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    MAX_EMAIL_CHARS: int = int(os.getenv("MAX_EMAIL_CHARS", "10000"))

    SECRET_KEY: str = os.getenv("SECRET_KEY", "change-this-in-production")
    APP_USERNAME: str = os.getenv("APP_USERNAME", "admin")
    APP_PASSWORD: str = os.getenv("APP_PASSWORD", "123456")


settings = Settings()