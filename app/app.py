from fastapi import FastAPI, HTTPException

from app.schemas import PostCreate, PostResponse


from app.db import Post, create_db_and_tables, get_async_session

from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager
from sqlalchemy import select



@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Create database tables
    await create_db_and_tables()
    yield
    # Shutdown: Any cleanup can be done here if necessary

app = FastAPI(lifespan=lifespan)



