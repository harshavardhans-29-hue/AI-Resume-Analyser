# AI Resume Analyzer

A beginner-friendly full-stack resume analysis project with a FastAPI backend and a responsive HTML/CSS/JavaScript frontend.

## Features
- Upload a resume in PDF or DOCX format
- Paste a job description
- Extract resume text on the backend
- Compare resume skills with the job description
- Show a match score, matched skills, missing skills, and improvement suggestions
- Sample resume text can be used to test the app

> This starter project uses transparent keyword/skill matching. It is an AI-inspired analyzer, not a hiring decision system. It does not send resume data to an external AI service.

## Project structure
```text
ai_resume_analyzer/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   └── analyzer.py
│   └── requirements.txt
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
└── README.md
```

## 1. Run the backend
Open a terminal in the project folder:

```bash
cd backend
python -m venv venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.\venv\Scripts\Activate.ps1
```

**macOS/Linux**
```bash
source venv/bin/activate
```

Install packages and start the API:

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend URL: `http://127.0.0.1:8000`  
API documentation: `http://127.0.0.1:8000/docs`

## 2. Run the frontend
Open `frontend/index.html` in your browser.

If the browser blocks local requests, run a small local server from the frontend folder:

```bash
python -m http.server 5500
```

Then open `http://127.0.0.1:5500`.

## 3. How to use
1. Start the backend.
2. Open the frontend.
3. Upload a PDF/DOCX resume.
4. Paste the job description.
5. Click **Analyze Resume**.

## Notes
- Supported files: `.pdf` and `.docx`
- Maximum upload size: 5 MB
- Resume text is processed locally by this backend and is not saved to MongoDB.
- The match score is a simple estimate based on skill overlap. It should not be used as the only basis for employment decisions.
