
from fastapi import APIRouter, UploadFile, File, HTTPException
import httpx

router = APIRouter()

AGENT_URL = "http://127.0.0.1:8001"

@router.post("/upload")
async def file_uploadation(file: UploadFile = File(...)):

    try:
        async with httpx.AsyncClient() as client:

            response = await client.post(
                f"{AGENT_URL}/internal/files",
                files={
                    "file": (
                        file.filename,
                        file.file,
                        file.content_type
                    )
                },
                timeout=None
            )

        if response.status_code != 200:
            raise HTTPException(
                status_code=502,
                detail="Storage Agent failed to save the file"
            )

        return response.json()

    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail="Storage Agent is unavailable"
        )
