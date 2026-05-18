import os 
import platform
from envparse import Env
from dotenv import load_dotenv

env = Env()
load_dotenv()

class Config:
    # DataBase
    DB_HOST = os.environ.get("DB_HOST")
    DB_PORT = os.environ.get("DB_PORT")
    DB_NAME = os.environ.get("DB_NAME")
    DB_PASS = os.environ.get("DB_PASS")
    DB_USER = os.environ.get("DB_USER")
    DATABASE_URL = env.str(
        "DATABASE_URL", 
        default = f"postgresql+asyncpg://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )
    if platform.system() == 'Linux':
        DATABASE_URL = env.str(
            "DATABASE_URL", 
            default = f"postgresql+asyncpg://{DB_USER}:{DB_PASS}@db:5432/{DB_NAME}"
        )
    # OpenAI
    OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
    PROXY_USERNAME = os.environ.get("PROXY_USERNAME")
    PROXY_PASS = os.environ.get("PROXY_PASS") 
    PROXY_ENDPOINT = os.environ.get("PROXY_ENDPOINT")
    # JWT
    SECRET_KEY = "9f018072657979ad62a02433206c11a93740e72b6cf00fe03f80567a8265f4d173863c5731d233fc1d7654529f91914d4ef65f713716fa86b6e2b1cef9dc83aa"
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 15
    REFRESH_TOKEN_EXPIRE_DAYS = 30
    # Telegram account
    API_ID = os.environ.get("API_ID")
    API_HASH = os.environ.get("API_HASH")
    BOT_CHATS = os.environ.get('BOT_CHATS')
    BOT_MEMBERS = os.environ.get('BOT_MEMBERS')
