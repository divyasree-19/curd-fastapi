from urllib.parse import quote_plus
from pydantic_settings import BaseSettings, SettingsConfigDict
from tortoise.contrib.fastapi import register_tortoise


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    db_user: str
    db_password: str
    db_host: str
    db_port: int
    db_name: str

    @property
    def database_url(self):
        # Encode password in case it has special chars
        encoded_password = quote_plus(self.db_password)
        return f"mysql://{self.db_user}:{encoded_password}@{self.db_host}:{self.db_port}/{self.db_name}"


# Create settings instance
config = Settings()

# List of Tortoise models
MODELS_LIST = ["app.models", "aerich.models"]  # Add your models module here

# Tortoise ORM config
TORTOISE_ORM = {
    "connections": {"default": config.database_url},
    "apps": {
        "models": {
            "models": MODELS_LIST,
            "default_connection": "default",
        },
    },
    "use_tz": True,
    "timezone": "UTC",
}


# Function to initialize DB with FastAPI
def init_db(app):
    try:
        register_tortoise(
            app,
            config=TORTOISE_ORM,
            generate_schemas=False,  # Use Aerich for migrations
            add_exception_handlers=True,
        )
        print("Database connected and models registered")
    except Exception as e:
        print(f"Error initializing database: {e}")
