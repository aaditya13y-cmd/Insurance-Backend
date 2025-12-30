from pydantic_settings import BaseSettings

class Settings(BaseSettings):

    DATABASE_URL:str
    SECRET_KEY:str
    ALGORITHM:str="HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES:int=5
    REFRESH_TOKEN_EXPIRE_DAYS:int=1

    CORS_ORIGINS:str="http://localhost:3000"

    MAX_FILE_SIZE_MB:int=5
    UPLOAD_DIR:str="./uploads"

    class Config:

        env_file=".env"
        case_sensitive=False

    @property
    def cors_origins_list(self):
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]


settings=Settings()
