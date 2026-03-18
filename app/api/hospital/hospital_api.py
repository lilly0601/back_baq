from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from api.hospital.hospital_schemas import HospitalCreate, HospitalRead

from data_access.db.session import get_db

from data_access.hospital.hospital_repository import HospitalRepository
from business_logic.hospital.hospital_service import HospitalService


router = APIRouter()

def get_doctor_service(db: AsyncSession = Depends(get_db)) -> HospitalService:
    repo = HospitalRepository(db)
    return HospitalService(repo)

@router.get("/all", response_model=list[HospitalRead])
async def get_doctors(
    service: HospitalService = Depends(get_doctor_service),
):
    return await service.get_all()

@router.post("/", response_model=HospitalCreate)
async def create_doctors(
    hospital: HospitalCreate,
    service: HospitalService = Depends(get_doctor_service)
):
    try:
        return await service.create_doctor(hospital)
    except ValueError as e:
        raise HTTPException (status_code=400, detail=str(e))