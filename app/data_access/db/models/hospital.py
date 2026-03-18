from sqlalchemy import (Column, String, TIMESTAMP, ForeignKey, Integer)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid

from data_access.db.base import Base

class Hospital(Base):
    __tablename__ = "hospitals"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), nullable=False, unique=True)
    city = Column(String(100))
    established_year = Column(Integer)

    doctors = relationship("Doctors", back_populates="hospital")