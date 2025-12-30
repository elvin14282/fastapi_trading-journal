from fastapi import APIRouter
from .endpoints import admin_router, users_router

router = APIRouter()

router.include_router(admin_router)
router.include_router(users_router)


