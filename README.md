
# Smart Resume Analyzer

A Python Flask-based web application that analyzes PDF resumes and identifies technical skills, missing keywords, and a skill match score.

## 1. Project Overview

Smart Resume Analyzer helps students and job seekers review the skills mentioned in their resumes.

Users can upload a PDF resume and receive an analysis showing:
- Skills found in the resume
- Missing skills from a predefined skills list
- Skill match score

## 2. Features

- PDF resume upload
- Automatic text extraction
- Technical skill identification
- Missing keyword identification
- Skill match score calculation
- File type and file size validation
- Error handling for invalid and unreadable PDFs
- Simple and responsive user interface

## 3. Technologies Used

- Python
- Flask
- PyPDF2
- Werkzeug
- HTML
- CSS

## 4. Project Structure

```text
Smart_Resume_Analyzer/
│
├── analyzer/
│   ├── __init__.py
│   ├── analyzer.py
│   ├── resume_parser.py
│   └── validator.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── uploads/
│   └── .gitkeep
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 5. Requirements

- Python 3.9 or later
- pip
- Visual Studio Code (recommended)

## 6. Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/Smart-Resume-Analyzer.git
```

Open the project folder:

```bash
cd Smart-Resume-Analyzer
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## 7. Run the Application

Start the Flask application:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 8. How to Use

1. Open the application in your browser.
2. Select a resume in PDF format.
3. Click the Analyze Resume button.
4. View the skill match score.
5. Review the skills found and missing skills.

## 9. Validation

The application validates:
- Only PDF files are accepted.
- Empty files are rejected.
- File size must not exceed 5 MB.
- Invalid filenames are rejected.

## 10. Error Handling

The application handles:
- Missing resume files
- Invalid file formats
- Empty PDF files
- Password-protected PDFs
- Unreadable PDFs
- Files larger than 5 MB
- Unexpected application errors
- Page not found errors

## 11. Limitations

- Only PDF resumes are supported.
- Scanned image-only PDFs are not supported.
- Skill matching uses a predefined skills list.
- The score is not an official resume quality or job suitability score.

## 12. Future Improvements

- Add AI-based resume recommendations.
- Support DOCX resumes.
- Add downloadable analysis reports.
- Add job-description matching.
- Improve skill categories.

## 13. Author

Developed as a Python project for learning Flask, validation, error handling, and clean project organization.

## 14. License

This project is available for educational purposes.
