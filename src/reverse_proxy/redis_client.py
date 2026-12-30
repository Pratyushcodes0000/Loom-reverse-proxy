from fastapi import FastAPI
import redis.asyncio as aioredis
from contextlib import asynccontextmanager
import asyncio
import hashlib

REDIS_URL = "redis://localhost:6379"

@asynccontextmanager
async def lifespan(app:FastAPI):
    app.state.redis = aioredis.from_url(REDIS_URL)
    yield
    await app.state.redis.aclose()
    
    
    
    
