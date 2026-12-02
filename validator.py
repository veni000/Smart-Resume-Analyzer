
import os
from werkzeug.utils import secure_filename

ALLOWED_EXTENSIONS = {"pdf"}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB


def validate_resume(file):
    """Validate uploaded resume file."""

    if not file or not file.filename:
        return False, "Please select a resume file."

    filename = secure_filename(file.filename)

    if not filename:
        return False, "Invalid file name."

    extension = os.path.splitext(filename)[1].lower()

    if extension not in {".pdf"}:
        return False, "Only PDF files are allowed."

    file.seek(0, os.SEEK_END)
    file_size = file.tell()
    file.seek(0)

    if file_size == 0:
        return False, "The uploaded file is empty."

    if file_size > MAX_FILE_SIZE:
        return False, "File size must not exceed 5 MB."

    return True, "Resume file is valid."
