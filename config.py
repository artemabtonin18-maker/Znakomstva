from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    bot_token: str = Field(..., alias="BOT_TOKEN")
    database_url: str = Field(..., alias="DATABASE_URL")
    redis_url: str = Field(..., alias="REDIS_URL")
    webhook_url: str = Field(..., alias="WEBHOOK_URL")
    webhook_secret: str = Field(..., alias="WEBHOOK_SECRET")
    admin_ids: str = Field("", alias="ADMIN_IDS")  # "123,456"
    media_root: str = Field("media", alias="MEDIA_ROOT")

    @property
    def admin_list(self) -> list[int]:
        return [int(x.strip()) for x in self.admin_ids.split(",") if x.strip()]

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
