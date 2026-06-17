from collections.abc import AsyncGenerator
import uuid
import os

from fastapi.params import Depends
from fastapi_users.db import SQLAlchemyUserDatabase, SQLAlchemyBaseUserTableUUID
from sqlalchemy import Column, String, Text, ForeignKey, DateTime
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import DeclarativeBase, relationship
import datetime

DATABASE_URL = os.environ["DATABASE_URL"]

class Base(DeclarativeBase):
    pass

class Post(Base):

    __tablename__ = "posts"

    id = Column(UUID(as_uuid = True), primary_key = True, default = uuid.uuid4)
    caption = Column(Text, nullable = False)
    url = Column(String, nullable = False)
    file_type = Column(String, nullable = False)
    file_name = Column(String, nullable = False)
    created_at = Column(DateTime, default = datetime.datetime.now())
    user_id = Column(UUID(as_uuid = True), ForeignKey("user.id"), nullable = False)

    user = relationship("User", back_populates = "posts")



class User(SQLAlchemyBaseUserTableUUID, Base):
    posts = relationship("Post", back_populates = "user")

engine = create_async_engine(DATABASE_URL)
async_session_maker = async_sessionmaker(engine, class_ = AsyncSession, expire_on_commit = False)

async def create_db_and_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as session:
        yield session

async def get_user_db(session : AsyncSession = Depends(get_async_session)):
    yield SQLAlchemyUserDatabase(session, User)

