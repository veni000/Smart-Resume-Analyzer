
import re

SKILLS_DATABASE = [
    "python",
    "java",
    "c++",
    "sql",
    "html",
    "css",
    "javascript",
    "flask",
    "django",
    "machine learning",
    "data analysis",
    "excel",
    "communication",
    "teamwork",
    "problem solving",
    "git",
    "github",
]


def analyze_resume(resume_text):
    """Analyze resume text and identify skills and missing keywords."""

    if not isinstance(resume_text, str) or not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    text = resume_text.lower()

    found_skills = [
        skill for skill in SKILLS_DATABASE
        if re.search(r"(?<!\w)" + re.escape(skill) + r"(?!\w)", text)
    ]

    missing_skills = [
        skill for skill in SKILLS_DATABASE
        if skill not in found_skills
    ]

    total_skills = len(SKILLS_DATABASE)
    score = round((len(found_skills) / total_skills) * 100)

    return {
        "found_skills": found_skills,
        "missing_skills": missing_skills,
        "score": score,
        "total_skills": len(found_skills),
    }
