
from io import BytesIO
from pathlib import Path
from bson import ObjectId
import fitz
from docx import Document
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.encoders import jsonable_encoder

from .analyzer import analyze_resume
app = FastAPI(title="AI Resume Analyzer API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MAX_FILE_SIZE = 5 * 1024 * 1024


@app.get("/")
def home():
    return {"message": "AI Resume Analyzer API is running"}


def extract_pdf(data: bytes) -> str:
    doc = fitz.open(stream=data, filetype="pdf")
    return "\n".join(page.get_text() for page in doc)


def extract_docx(data: bytes) -> str:
    doc = Document(BytesIO(data))
    parts = [p.text for p in doc.paragraphs]

    for table in doc.tables:
        for row in table.rows:
            parts.append(" ".join(cell.text for cell in row.cells))

    return "\n".join(parts)


@app.post("/api/analyze")
async def analyze(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):
    filename = resume.filename or ""
    extension = Path(filename).suffix.lower()

    if extension not in [".pdf", ".docx"]:
        raise HTTPException(
            status_code=400,
            detail="Upload a PDF or DOCX resume."
        )

    data = await resume.read()

    if not data:
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is empty."
        )

    if len(data) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail="File is too large. Maximum size is 5 MB."
        )

    try:
        if extension == ".pdf":
            resume_text = extract_pdf(data)
        else:
            resume_text = extract_docx(data)

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Could not read this file. Please upload a valid PDF or DOCX."
        )

    try:
        result = analyze_resume(resume_text, job_description)

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Resume analysis failed."
        )

    return jsonable_encoder(result)

@app.get("/api/resumes")
def get_resumes():
    from .database import resume_collection

    resumes = list(
        resume_collection.find().sort("created_at", -1)
    )

    for resume in resumes:
        resume["_id"] = str(resume["_id"])

    return resumes

@app.get("/api/resumes/{resume_id}")
def get_resume(resume_id: str):
    from .database import resume_collection

    if not ObjectId.is_valid(resume_id):
        raise HTTPException(status_code=400, detail="Invalid resume ID")

    resume = resume_collection.find_one(
        {"_id": ObjectId(resume_id)}
    )

    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")

    resume["_id"] = str(resume["_id"])

    return resume