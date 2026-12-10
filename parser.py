import pdfplumber
import re

def extract_resume(file):
    text = ""

    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    lines = text.strip().split("\n")
    name = lines[0].strip() if lines else "Not found"

    email = re.findall(r'[\w.+-]+@[\w.-]+\.\w+', text)
    phone = re.findall(r'\+?\d[\d\s()-]{8,}\d', text)

    skills_list = [
        "Python", "Java", "C++", "SQL", "HTML",
        "CSS", "JavaScript", "Flask", "Machine Learning"
    ]

    skills = [
        skill for skill in skills_list
        if skill.lower() in text.lower()
    ]

    return {
        "name": name,
        "email": email[0] if email else "Not found",
        "phone": phone[0] if phone else "Not found",
        "skills": skills if skills else ["Not found"]
    }