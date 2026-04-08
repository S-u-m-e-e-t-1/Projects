import os

class Settings:
    PROJECT_NAME = "Healthcare System"
    VERSION = "1.0.0"

    SECRET_KEY = "your_secret_key"
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 60

settings = Settings()