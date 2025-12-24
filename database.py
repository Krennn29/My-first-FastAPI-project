from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, MappedAsDataclass
from typing import Annotated
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

DATABASE_URL = "mysql+aiomysql://admin_user:password@localhost:3306/new_schema"

engine = create_async_engine(DATABASE_URL, echo=True, pool_pre_ping=True, pool_recycle=3600,)

new_session = async_sessionmaker(engine, expire_on_commit=False,)

class Model(MappedAsDataclass, DeclarativeBase):
    pass

async def get_db():
    async with new_session() as session:
        yield session

SessionDep = Annotated[AsyncSession, Depends(get_db)]
