# step2_preprocessing.py
import fitz  # PyMuPDF
import docx
import spacy
import nltk
from nltk.corpus import stopwords
import string

# -----------------------------
# 1. Setup
# -----------------------------
nltk.download("stopwords")
nlp = spacy.load("en_core_web_sm")

# -----------------------------
# 2. Resume Extractors
# -----------------------------
def extract_text_from_pdf(filepath):
    text = ""
    pdf = fitz.open(filepath)
    for page in pdf:
        text += page.get_text()
    return text

def extract_text_from_docx(filepath):
    doc = docx.Document(filepath)
    text = " ".join([para.text for para in doc.paragraphs])
    return text

# -----------------------------
# 3. Text Preprocessing
# -----------------------------
def preprocess_text(text):
    # Lowercase
    text = text.lower()
    # Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))
    # Tokenize + Lemmatize with spaCy
    doc = nlp(text)
    tokens = [
        token.lemma_
        for token in doc
        if token.is_stop == False and token.is_alpha
    ]
    return tokens

# -----------------------------
# 4. Test
# -----------------------------
if __name__ == "__main__":
    # Example Job Description (normally you’d input or paste this)
    job_description = """
    We are looking for a Python Developer with experience in Machine Learning,
    SQL databases, and cloud platforms such as AWS or Azure. Knowledge of Docker is a plus.
    """

    # Example Resume (you can swap this with your extracted text)
    resume_text = """
    Experienced Python developer skilled in data analysis, Pandas, NumPy, and cloud deployment on AWS.
    Worked with SQL and basic ML projects. Familiar with Docker for containerization.
    """

    # Preprocess both
    jd_tokens = preprocess_text(job_description)
    resume_tokens = preprocess_text(resume_text)

    print("Cleaned Job Description Tokens:\n", jd_tokens[:30])
    print("\nCleaned Resume Tokens:\n", resume_tokens[:30])

