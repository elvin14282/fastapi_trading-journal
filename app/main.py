from fastapi import FastAPI
from app.api.v1.api import router

app = FastAPI(
    title="TRADING JOURNAL",
    version="0.1.0",
)

app.include_router(router)