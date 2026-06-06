from fastapi import FastAPI
from app import models
from app.database import engine
from app.api import offboarding  # අපි දැන් හදපු ෆයිල් එක ඉම්පෝර්ට් කිරීම

# Database එකේ Tables හැදීම
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Smart-Sweeper Platform",
    description="Enterprise One-Click Automated Offboarding & Security Platform",
    version="2.0.0" # අපි සිස්ටම් එක Advance කලා!
)

# අපේ අලුත් Advance Router එක මුළු ඇප් එකටම සම්බන්ධ කිරීම (Include Router)
app.include_router(offboarding.router)

@app.get("/", tags=["Root"])
def read_root():
    return {
        "platform": "Smart-Sweeper",
        "version": "2.0.0",
        "status": "Operational",
        "environment": "Development/Local"
    }