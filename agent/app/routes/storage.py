from fastapi import UploadFile,File,APIRouter
import pathlib
import shutil
import uuid

router=APIRouter()

@router.post("/internal/files")
def upload_file(file:UploadFile=File(...)):
    file_id=uuid.uuid4()
    file_id=file_id.hex
    original_file=file.filename
    file_extension=pathlib.Path(original_file).suffix
    stored_filename=file_id+file_extension

    storage_path = pathlib.Path("storage")
    storage_path.mkdir(parents=True,exist_ok=True)
    destination_path=storage_path/stored_filename

    with open(destination_path,"wb")as destination:
        shutil.copyfileobj(file.file,destination)

    return{
    "message": "File uploaded successfully",
    "file_id": file_id,
    "original_filename":original_file,
    "stored_filename": stored_filename
}