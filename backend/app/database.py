from collections.abc import Generator
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from app.config import settings

database_url = URL.create(
    drivername="postgresql+psycopg",
    username=settings.db_user, 
    password=settings.db_password.get_secret_value(),
    host=settings.db_host,
    port=settings.db_port,
    database=settings.db_name
)

engine = create_engine(database_url,pool_pre_ping=True)

def get_db() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session