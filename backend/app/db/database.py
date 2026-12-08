from sqlalchemy.ext.asyncio import (
  AsyncSession,
  async_sessionmaker,
  create_async_engine,
)

from app.core.config import settings


engine = create_async_engine(
  settings.database_url,
  pool_pre_ping=True,      # test each connection before using it
  pool_recycle=240,        # replace connections before Neon's 5 min suspend
  connect_args={"timeout": 30, "command_timeout": 30},
)

AsyncSessionLocal = async_sessionmaker(
  bind=engine,
  class_=AsyncSession,
  expire_on_commit=False,
)


async def get_db():
  async with AsyncSessionLocal() as session:
    yield session