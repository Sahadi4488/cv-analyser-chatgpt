import streamlit as st
from preprocessing import preprocess_text
from match_score import calculate_match_score
from suggestions import generate_suggestions
from skills_matching import skills_dict
import fitz  # PyMuPDF for PDF
import docx

# -----------------------------
# 1. Helper functions
# -----------------------------
def read_pdf(file):
    doc = fitz.open(stream=file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def read_docx(file):
    doc = docx.Document(file)
    return " ".join([para.text for para in doc.paragraphs])

# -----------------------------
# 2. Streamlit UI
# -----------------------------
st.set_page_config(page_title="AI Resume & Job Match Analyzer", layout="wide")
st.title("📄 AI Resume & Job Match Analyzer")

st.markdown("Upload your resume and paste a job description to see your match score and improvement suggestions.")

# Resume upload
resume_file = st.file_uploader("Upload your Resume (PDF/DOCX)", type=["pdf", "docx"])
resume_text = ""

if resume_file:
    if resume_file.type == "application/pdf":
        resume_text = read_pdf(resume_file)
    elif resume_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        resume_text = read_docx(resume_file)

# Job description input
job_description = st.text_area("Paste Job Description here")

# -----------------------------
# 3. Process when user clicks
# -----------------------------
if st.button("Analyze Resume"):

    if not resume_text or not job_description:
        st.error("Please upload a resume and paste a job description.")
    else:
        jd_tokens = preprocess_text(job_description)
        resume_tokens = preprocess_text(resume_text)

        # Calculate score
        result = calculate_match_score(resume_tokens, jd_tokens, skills_dict)
        suggestions = generate_suggestions(result)

        # Display results
        st.subheader("📊 Results")
        st.metric("Match Score", f"{result['score']} %")

        st.write("**Matched Skills:**", ", ".join(result['matched']) if result['matched'] else "None")
        st.write("**Missing Skills:**", ", ".join(result['missing']) if result['missing'] else "None")

        st.subheader("💡 Suggestions")
        for s in suggestions:
            st.write("- " + s)
