
from PyPDF2 import PdfReader


def extract_resume_text(file):
    """Extract text from an uploaded PDF resume."""

    try:
        file.seek(0)
        reader = PdfReader(file)

        if reader.is_encrypted:
            raise ValueError(
                "Password-protected PDFs are not supported."
            )

        extracted_text = ""

        for page in reader.pages:
            extracted_text += page.extract_text() or ""

        if not extracted_text.strip():
            raise ValueError(
                "No readable text found. Please upload a text-based PDF."
            )

        return extracted_text

    except ValueError:
        raise

    except Exception as error:
        raise ValueError(
            "Unable to read this PDF. Please upload a valid PDF resume."
        ) from error
