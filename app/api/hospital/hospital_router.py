from fastapi import APIRouter
from . import hospital_api

router = APIRouter()

router = APIRouter(
    prefix="/hospital"
)

router.include_router(
    hospital_api.router,
    tags=["hospitals"]
)

