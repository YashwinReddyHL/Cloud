
from fastapi import APIRouter, UploadFile, File, HTTPException
import httpx
from app.database.connection import get_all_files,save_file_metadata

router = APIRouter()

AGENT_URL = "http://127.0.0.1:8001"
STORAGE_NODE = "Cloud1"


@router.post("/upload")
async def file_uploadation(file: UploadFile = File(...)):

    try:
        file.file.seek(0, 2)
        file_size = file.file.tell()
        file.file.seek(0)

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

        agent_result = response.json()

        save_file_metadata(
            file_id=agent_result["file_id"],
            original_filename=agent_result["original_filename"],
            stored_filename=agent_result["stored_filename"],
            storage_node=STORAGE_NODE,
            file_size=file_size
        )

        return {
            "message": "File uploaded and metadata saved successfully",
            "file": agent_result,
            "storage_node": STORAGE_NODE,
            "file_size": file_size
        }

    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail="Storage Agent is unavailable"
        )
@router.get("/list")
def list_uploaded_files():

    files = get_all_files()

    return {
        "total_files": len(files),
        "files": [
            {
                "file_id": file[0],
                "original_filename": file[1],
                "stored_filename": file[2],
                "storage_node": file[3],
                "file_size": file[4],
                "upload_time": file[5]
            }
            for file in files
        ]
    }