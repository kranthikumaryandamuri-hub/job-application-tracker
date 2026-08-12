from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Job Application Tracker API")


# ============================================================
# 1. IN-MEMORY DATABASE
# ============================================================

applications_db = {
    1: {
        "company": "Deloitte",
        "role": "Data Analyst",
        "location": "Hyderabad",
        "job_type": "Full Time",
        "work_mode": "Hybrid",
        "source": "LinkedIn",
        "salary": 600000,
        "status": "Applied",
        "job_url": "https://example.com/deloitte",
        "notes": "Applied through LinkedIn"
    },

    2: {
        "company": "TCS",
        "role": "Python Developer",
        "location": "Hyderabad",
        "job_type": "Full Time",
        "work_mode": "On-site",
        "source": "Naukri",
        "salary": 500000,
        "status": "Interview",
        "job_url": "https://example.com/tcs",
        "notes": "Technical interview scheduled"
    },

    3: {
        "company": "Infosys",
        "role": "Data Analyst",
        "location": "Bangalore",
        "job_type": "Full Time",
        "work_mode": "Hybrid",
        "source": "Company Website",
        "salary": 550000,
        "status": "Rejected",
        "job_url": "https://example.com/infosys",
        "notes": "Application rejected"
    }
}


# ============================================================
# 2. DATA VALIDATION MODEL
# ============================================================

class JobApplication(BaseModel):

    company: str
    role: str
    location: str
    job_type: str
    work_mode: str
    source: str
    salary: float
    status: str
    job_url: str
    notes: str


# ============================================================
# 3. READ (GET)
#    View all applications / Filter by status
# ============================================================

@app.get("/applications/")
def get_applications(status: str = None):

    if status:

        filtered = {
            application_id: application
            for application_id, application in applications_db.items()
            if application["status"].lower() == status.lower()
        }

        return filtered

    return applications_db


# ============================================================
# 4. READ SINGLE APPLICATION BY ID
# ============================================================

@app.get("/applications/{application_id}")
def get_application(application_id: int):

    if application_id not in applications_db:
        return {"error": "Job application not found"}

    return applications_db[application_id]


# ============================================================
# 5. CREATE (POST)
#    Add New Job Application
# ============================================================

@app.post("/applications/")
def create_application(application: JobApplication):

    new_id = max(applications_db.keys(), default=0) + 1

    applications_db[new_id] = application.model_dump()

    return {
        "message": "Job application created successfully",
        "application_id": new_id,
        "data": applications_db[new_id]
    }


# ============================================================
# 6. UPDATE (PUT)
#    Update Existing Job Application
# ============================================================

@app.put("/applications/{application_id}")
def update_application(
    application_id: int,
    updated_application: JobApplication
):

    if application_id not in applications_db:
        return {"error": "Job application not found"}

    applications_db[application_id] = updated_application.model_dump()

    return {
        "message": "Job application updated successfully",
        "data": applications_db[application_id]
    }


# ============================================================
# 7. DELETE (DELETE)
#    Remove Job Application
# ============================================================

@app.delete("/applications/{application_id}")
def delete_application(application_id: int):

    if application_id not in applications_db:
        return {"error": "Job application not found"}

    deleted = applications_db.pop(application_id)

    return {
        "message": "Job application deleted successfully",
        "deleted_data": deleted
    }


# ============================================================
# 8. APPLICATION STATISTICS
# ============================================================

@app.get("/stats/")
def get_statistics():

    total = len(applications_db)

    applied = 0
    shortlisted = 0
    interviews = 0
    offers = 0
    rejected = 0

    for application in applications_db.values():

        status = application["status"].lower()

        if status == "applied":
            applied += 1

        elif status == "shortlisted":
            shortlisted += 1

        elif status in ["interview", "technical round", "hr round"]:
            interviews += 1

        elif status == "offer":
            offers += 1

        elif status == "rejected":
            rejected += 1

    return {
        "total_applications": total,
        "applied": applied,
        "shortlisted": shortlisted,
        "interviews": interviews,
        "offers": offers,
        "rejected": rejected
    }