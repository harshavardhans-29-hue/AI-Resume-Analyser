import re

SKILLS = [
    "python", "java", "c", "c++", "javascript", "typescript", "html", "css",
    "react", "next.js", "node.js", "express", "fastapi", "flask", "django",
    "sql", "mysql", "postgresql", "mongodb", "supabase", "firebase",
    "pandas", "numpy", "matplotlib", "scikit-learn", "machine learning",
    "deep learning", "artificial intelligence", "nlp", "data analysis",
    "data visualization", "power bi", "tableau", "streamlit",
    "git", "github", "docker", "aws", "azure", "rest api",
    "communication", "teamwork", "problem solving", "leadership",
    "project management", "excel"
]

def clean_text(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()

def find_skills(text: str):
    lowered = clean_text(text).lower()
    found = []
    for skill in SKILLS:
        pattern = r"(?<![a-z0-9])" + re.escape(skill.lower()) + r"(?![a-z0-9])"
        if re.search(pattern, lowered):
            found.append(skill)
    return sorted(found)

def analyze_resume(resume_text: str, job_description: str):
    resume_text = clean_text(resume_text)
    job_description = clean_text(job_description)

    if len(resume_text) < 30:
        raise ValueError("The resume text is too short. Please upload a readable resume.")
    if len(job_description) < 20:
        raise ValueError("Please enter a job description with at least a few sentences.")

    resume_skills = find_skills(resume_text)
    job_skills = find_skills(job_description)

    if job_skills:
        matched = [skill for skill in job_skills if skill in resume_skills]
        missing = [skill for skill in job_skills if skill not in resume_skills]
        score = round((len(matched) / len(job_skills)) * 100)
    else:
        matched = []
        missing = []
        score = 0

    suggestions = []
    if missing:
        suggestions.append("If you genuinely have experience with these skills, add clear examples: " + ", ".join(missing[:8]) + ".")
    if not re.search(r"\b(project|projects)\b", resume_text, re.I):
        suggestions.append("Add a Projects section with the problem, tools used, and your contribution.")
    if not re.search(r"\b(internship|experience|work experience)\b", resume_text, re.I):
        suggestions.append("Add relevant internship, volunteering, or practical experience where applicable.")
    if not re.search(r"\b(education|degree|university|college)\b", resume_text, re.I):
        suggestions.append("Make your education details easy to find.")
    if len(resume_text.split()) < 120:
        suggestions.append("Your resume text looks brief. Add relevant achievements and measurable project outcomes.")
    suggestions.append("Use action verbs and quantify results where possible, without adding claims that are not true.")

    return {
        "match_score": score,
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "matched_skills": matched,
        "missing_skills": missing,
        "suggestions": suggestions,
        "summary": f"Found {len(matched)} matching skills out of {len(job_skills)} skills detected in the job description."
    }
