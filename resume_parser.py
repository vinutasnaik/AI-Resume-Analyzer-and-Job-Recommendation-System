
from pypdf import PdfReader
from docx import Document
from io import BytesIO


def extract_text_from_pdf(file):
    """Extract text from a PDF resume."""
    try:
        pdf = PdfReader(file)
        text = ""

        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text

    except Exception as e:
        return f"Error reading PDF: {e}"


def extract_text_from_docx(file):
    """Extract text from a DOCX resume."""
    try:
        document = Document(file)
        text = ""

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

        return text

    except Exception as e:
        return f"Error reading DOCX: {e}"


def extract_resume_text(uploaded_file):
    """Identify the file type and extract resume text."""

    file_name = uploaded_file.name.lower()

    file_content = BytesIO(uploaded_file.getvalue())

    if file_name.endswith(".pdf"):
        return extract_text_from_pdf(file_content)

    elif file_name.endswith(".docx"):
        return extract_text_from_docx(file_content)

    else:
        raise ValueError("Only PDF and DOCX files are supported.")
