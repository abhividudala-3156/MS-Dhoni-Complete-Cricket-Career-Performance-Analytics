from sqlalchemy import create_engine
from config import DATABASE_URL

def get_engine():
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL is missing. Set it in the project .env file.")
    return create_engine(DATABASE_URL, pool_pre_ping=True, future=True)
