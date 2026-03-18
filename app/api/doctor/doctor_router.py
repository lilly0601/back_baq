from fastapi import APIRouter
from . import doctor_api

router = APIRouter()

router = APIRouter(
    prefix="/hospital"
)

router.include_router(
    doctor_api.router,
    tags=["doctors"]
)

