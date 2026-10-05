# step4_match_score.py
from preprocessing import preprocess_text
from skills_matching import extract_skills, skills_dict

# -----------------------------
# 1. Calculate Match Score
# -----------------------------
def calculate_match_score(resume_tokens, jd_tokens, skills_list):
    jd_skills = extract_skills(jd_tokens, skills_list)
    resume_skills = extract_skills(resume_tokens, skills_list)

    matched = jd_skills.intersection(resume_skills)
    missing = jd_skills.difference(resume_skills)

    if len(jd_skills) > 0:
        score = (len(matched) / len(jd_skills)) * 100
    else:
        score = 0

    return {
        "jd_skills": jd_skills,
        "resume_skills": resume_skills,
        "matched": matched,
        "missing": missing,
        "score": round(score, 2)
    }


# -----------------------------
# 2. Test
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

    jd_tokens = preprocess_text(job_description)
    resume_tokens = preprocess_text(resume_text)

    result = calculate_match_score(resume_tokens, jd_tokens, skills_dict)

    print("Job requires:", result["jd_skills"])
    print("Resume has:", result["resume_skills"])
    print("Matched skills:", result["matched"])
    print("Missing skills:", result["missing"])
    print("Match Score:", result["score"], "%")
