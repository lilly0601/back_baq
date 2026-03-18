from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from data_access.db.models.doctor import Doctor


class DoctorRepository:
    def __init__ (self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> list[Doctor]:
        result = await self.db.execute(select(Doctor))
        return result.scalars().all()
    
    async def create(self, doctor: Doctor) -> Doctor:
        self.db.add(doctor)
        await self.db.commit()
        await self.db.refresh(doctor)

