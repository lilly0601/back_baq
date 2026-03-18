from fastapi import APIRouter
from api.doctor.doctor_router import router as doctor_router
from api.hospital.hospital_router import router as hospital_router

api_router = APIRouter()

api_router.include_router(
    doctor_router,
    prefix="/api"
)

api_router.include_router(
    hospital_router,
    prefix="/api"
)
