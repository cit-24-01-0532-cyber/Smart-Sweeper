from sqlalchemy import Column, String, DateTime
import datetime
from app.database import Base

class OffboardingRecord(Base):
    __tablename__ = "offboarding_records"

    id = Column(String, primary_key=True, index=True)
    employee_id = Column(String, index=True, nullable=False)
    reason = Column(String, nullable=True)         # අයින් වීමට හේතුව (Resigned/Terminated)
    authorized_by = Column(String, nullable=True)  # HR නිලධාරියාගේ නම
    status = Column(String, default="IN_PROGRESS") # IN_PROGRESS, COMPLETED, FAILED
    initiated_at = Column(DateTime, default=datetime.datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)