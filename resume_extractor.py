# resume_extractor.py
import fitz  # PyMuPDF
import docx

# Function to extract text from PDF
def extract_text_from_pdf(filepath):
    text = ""
    pdf = fitz.open(filepath)
    for page in pdf:
        text += page.get_text()
    return text

# Function to extract text from DOCX
def extract_text_from_docx(filepath):
    doc = docx.Document(filepath)
    text = " ".join([para.text for para in doc.paragraphs])
    return text

# Test
if __name__ == "__main__":
    pdf_text = extract_text_from_pdf("sample_resume.pdf")   # Replace with your file
    docx_text = extract_text_from_docx("sample_resume.docx") # Replace with your file

    print("PDF Resume:\n", pdf_text[:500])  # Show first 500 chars
    print("\nDOCX Resume:\n", docx_text[:500])
