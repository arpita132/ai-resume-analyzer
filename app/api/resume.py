from fastapi import APIRouter, UploadFile, File, Form
import uuid

router = APIRouter()

@router.post("/analyze")
async def analyze_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):
    return {
        "task_id": str(uuid.uuid4()),
        "filename": file.filename,
        "job_description": job_description
    }