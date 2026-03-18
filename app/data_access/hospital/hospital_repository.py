from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from data_access.db.models.hospital import Hospital


class HospitalRepository:
    def __init__ (self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> list[Hospital]:
        result = await self.db.execute(select(Hospital))
        return result.scalars().all()
    
    async def create(self, hospital: Hospital) -> Hospital:
        self.db.add(hospital)
        await self.db.commit()
        await self.db.refresh(hospital)

