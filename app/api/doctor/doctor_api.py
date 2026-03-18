from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from api.doctor.doctor_schemas import DoctorCreate, DoctorRead

from data_access.db.session import get_db

from data_access.doctor.doctor_repository import DoctorRepository
from business_logic.doctor.doctor_service import DoctorService


router = APIRouter()

def get_doctor_service(db: AsyncSession = Depends(get_db)) -> DoctorService:
    repo = DoctorRepository(db)
    return DoctorService(repo)

@router.get("/all", response_model=list[DoctorRead])
async def get_doctors(
    service: DoctorService = Depends(get_doctor_service),
):
    return await service.get_all()

@router.post("/", response_model=DoctorCreate)
async def create_doctors(
    doctor: DoctorCreate,
    service: DoctorService = Depends(get_doctor_service)
):
    try:
        return await service.create_doctor(doctor)
    except ValueError as e:
        raise HTTPException (status_code=400, detail=str(e))