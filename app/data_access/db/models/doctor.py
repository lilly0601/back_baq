from sqlalchemy import (Column, String, ForeignKey, TIMESTAMP)
from sqlalchemy.dialects.postgresql import UUID
import uuid
from sqlalchemy.orm import relationship, declarative_base
from sqlalchemy.sql import func

from data_access.db.base import Base

class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    full_name = Column(String(255), nullable=False, unique=True)
    specialization = Column(String(100))

    hospital_id = Column(UUID(as_uuid=True), ForeignKey("hospitals.id"))

    hospital_id = relationship("Hospital", back_populates="doctors")

