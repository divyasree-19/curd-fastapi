from fastapi import FastAPI
from tortoise.contrib.fastapi import register_tortoise
from app.routes import router
from app.settings import TORTOISE_ORM
from app.settings import init_db

# 1.Create FastAPI app
app = FastAPI(title="FastAPI + Tortoise ORM + MySQL")

# 2️.Include API routes
app.include_router(router)

# 3️.Initialize Tortoise ORM with Aerich migrations
init_db(app)