from app.database import resume_collection, test_connection

test_connection()

data = {
    "candidate_name": "Test User",
    "file_name": "resume.pdf",
    "skills": ["Python", "Flask", "MongoDB"],
    "experience": "Fresher",
    "score": 85
}

result = resume_collection.insert_one(data)

print("Resume saved successfully!")
print("ID:", result.inserted_id)