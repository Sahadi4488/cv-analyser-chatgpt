# step3_skills_matching.py
from preprocessing import preprocess_text

# -----------------------------
# 1. Define Skills Dictionary
# -----------------------------
skills_dict = [
    "python", "java", "c++", "sql", "aws", "azure", "gcp",
    "docker", "kubernetes", "git", "linux", "javascript",
    "machine learning", "deep learning", "tensorflow", "pytorch",
    "html", "css", "django", "flask", "pandas", "numpy"
]

# -----------------------------
# 2. Extract Skills
# -----------------------------
def extract_skills(tokens, skills_list):
    found = []
    for skill in skills_list:
        # multi-word skill check (like "machine learning")
        if skill in " ".join(tokens):
            found.append(skill)
        elif skill in tokens:
            found.append(skill)
    return set(found)

# -----------------------------
# 3. Test
# -----------------------------
if __name__ == "__main__":
    job_description = """
    Looking for a Python Developer with experience in Machine Learning,
    SQL databases, and cloud platforms like AWS or Azure. Docker is a plus.
    """

    resume_text = """
    Experienced Python developer skilled in Pandas, NumPy, SQL, and AWS deployment.
    Built ML models and worked with Docker for containerization.
    """

    # Preprocess both
    jd_tokens = preprocess_text(job_description)
    resume_tokens = preprocess_text(resume_text)

    # Extract skills
    jd_skills = extract_skills(jd_tokens, skills_dict)
    resume_skills = extract_skills(resume_tokens, skills_dict)

    # Compare
    common_skills = jd_skills.intersection(resume_skills)
    missing_skills = jd_skills.difference(resume_skills)

    print("Job requires:", jd_skills)
    print("Resume has:", resume_skills)
    print("Matched skills:", common_skills)
    print("Missing skills:", missing_skills)
