from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.file_handler import save_upload_file, remove_file
from app.services.transcribe import transcribe_audio
from app.models.response_models import TranscriptionResponse

router = APIRouter()

@router.post("/transcribe", response_model=TranscriptionResponse)
async def transcribe_endpoint(file: UploadFile = File(...)):
    try:
        file_path = await save_upload_file(file)
        result = transcribe_audio(file_path)
        remove_file(file_path)
        return TranscriptionResponse(text=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
