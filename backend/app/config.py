"""应用配置，从环境变量加载"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # 数据库（本地 SQLite，零依赖）
    database_url: str = "sqlite+aiosqlite:///./promptcanvas.db"
    redis_url: str = ""  # 本地无需 Redis

    # S3（本地无需，使用占位）
    s3_endpoint: str = ""
    s3_access_key: str = ""
    s3_secret_key: str = ""
    s3_bucket: str = ""

    # LLM（可选配置）
    llm_api_key: str = ""
    llm_model: str = "gpt-4o"
    llm_fast_model: str = "gpt-4o-mini"

    # Image Gen
    image_gen_provider: str = "stub"  # 本地使用 stub 模式
    openai_api_key: str = ""
    replicate_api_token: str = ""

    # App
    app_name: str = "PromptCanvas"
    debug: bool = True
    cors_origins: list[str] = ["*"]

    # Session
    session_ttl_seconds: int = 3600

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
