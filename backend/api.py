from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from starlette.background import BackgroundTask
from logic.processing import process_workbook
import os
import shutil
import tempfile

router = APIRouter()


@router.get("/download-template")
def download_template():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    template_path = os.path.join(base_dir, "data", "Template.xlsx")

    return FileResponse(
        path=template_path,
        filename="Template.xlsx",
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    temp_dir = tempfile.mkdtemp()

    try:
        input_path = os.path.join(temp_dir, file.filename)

        with open(input_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        output_path = os.path.join(temp_dir, "output.xlsx")

        process_workbook(input_path, output_path)

        return FileResponse(
            path=output_path,
            filename="output.xlsx",
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            background=BackgroundTask(shutil.rmtree, temp_dir, ignore_errors=True)
        )

    except ValueError as e:
        shutil.rmtree(temp_dir, ignore_errors=True)
        raise HTTPException(status_code=400, detail=str(e))

    except Exception:
        shutil.rmtree(temp_dir, ignore_errors=True)
        raise HTTPException(
            status_code=500,
            detail="Something went wrong while processing the file."
        )