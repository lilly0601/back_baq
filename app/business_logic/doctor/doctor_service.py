from api.doctor.doctor_schemas import DoctorCreate
from data_access.doctor.doctor_repository import DoctorRepository
from data_access.db.models.doctor import Doctor


class DoctorService:
    def __init__(self, repo: DoctorRepository):
        self.repo = repo

    async def get_all(self) -> list[Doctor]:
        result = await self.repo.get_all()


    async def create(self, data: DoctorCreate):
        doctor = Doctor(
            full_name=data.full_name,
            specialization=data.specialization,
            hospital_id=data.hospital_id
        )

