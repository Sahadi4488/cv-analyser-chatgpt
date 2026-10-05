# step5_suggestions.py
from match_score import calculate_match_score
from preprocessing import preprocess_text
from skills_matching import skills_dict

# -----------------------------
# 1. Rule-Based Suggestions
# -----------------------------
def generate_suggestions(result):
    suggestions = []
    
    # Missing skills
    for skill in result["missing"]:
        suggestions.append(f"Consider adding a project or experience with {skill}.")

    # Low score tips
    if result["score"] < 50:
        suggestions.append("Your resume has a low match score. Try tailoring it more to the job description.")
    
    if result["score"] < 70 and "python" in result["jd_skills"] and "python" not in result["resume_skills"]:
        suggestions.append("Mention Python experience explicitly if you have it.")
    
    if "aws" in result["missing"]:
        suggestions.append("Highlight any cloud deployment experience, especially AWS.")
    
    return suggestions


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

    # Preprocess
    jd_tokens = preprocess_text(job_description)
    resume_tokens = preprocess_text(resume_text)

    # Match result
    result = calculate_match_score(resume_tokens, jd_tokens, skills_dict)

    # Suggestions
    suggestions = generate_suggestions(result)

    print("Match Score:", result["score"], "%")
    print("Missing Skills:", result["missing"])
    print("\nSuggestions:")
    for s in suggestions:
        print("-", s)
