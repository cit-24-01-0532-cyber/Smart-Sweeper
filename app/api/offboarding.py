from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
import uuid
import datetime

from app import models
from app.database import get_db

router = APIRouter(
    prefix="/api/v1/offboard",
    tags=["Offboarding Automation Core"]
)

# Data Validation Schema
class OffboardRequest(BaseModel):
    employee_id: str
    reason: str
    authorized_by: str

class StatusUpdateRequest(BaseModel):
    status: str 


@router.post("/", status_code=status.HTTP_201_CREATED)
def trigger_offboarding(request: OffboardRequest, db: Session = Depends(get_db)):
    if not request.employee_id.strip():
        raise HTTPException(status_code=400, detail="Employee ID cannot be empty")
        
    job_id = str(uuid.uuid4())
    new_job = models.OffboardingRecord(
        id=job_id,
        employee_id=request.employee_id,
        reason=request.reason,
        authorized_by=request.authorized_by,
        status="IN_PROGRESS"
    )
    
    db.add(new_job)
    db.commit()
    db.refresh(new_job)
    return {"message": "Workflow Started", "job_id": job_id, "initial_status": new_job.status}


@router.get("/")
def get_all_offboarding_jobs(db: Session = Depends(get_db)):
    jobs = db.query(models.OffboardingRecord).all()
    return jobs

# 3. [PUT] වැඩක් අවසන් වූ පසු එහි Status එක වෙනස් කිරීම (Update)
@router.put("/{job_id}")
def update_job_status(job_id: str, request: StatusUpdateRequest, db: Session = Depends(get_db)):
    job = db.query(models.OffboardingRecord).filter(models.OffboardingRecord.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
        
    job.status = request.status
    if request.status in ["COMPLETED", "FAILED"]:
        job.completed_at = datetime.datetime.utcnow()
        
    db.commit()
    return {"message": "Job status updated successfully", "job_id": job_id, "new_status": job.status}