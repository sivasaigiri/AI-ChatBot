import pymupdf
from fastapi import FastAPI, UploadFile, File

app = FastAPI()

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    contents = await file.read()

    pdf = pymupdf.open(
        stream=contents,
        filetype="pdf"
    )

    extracted_text = ""

    for page in pdf:
        extracted_text += page.get_text()

    pdf.close()

    return {
        "filename": file.filename,
        "extracted_text": extracted_text
    }
