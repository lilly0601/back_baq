from api.hospital.hospital_schemas import HospitalCreate, HospitalRead
from data_access.hospital.hospital_repository import DoctorRepository
from data_access.db.models.hospital import Hospital

class HospitalService:
    def __init__(self, repo: DoctorRepository):
        self.repo = repo

    async def get_all(self):
        return await self.repo.get_all()
    
    async def create(self, data: HospitalCreate):
        hospital = Hospital(
            name=data.name,
            city=data.city,
            established_year = data.established_year 
        )

        return await self.repo.create(hospital)
