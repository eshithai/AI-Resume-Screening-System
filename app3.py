from resume_matcher import extract_skills, read_text_file


resume_text = read_text_file("data/Sudharshan_CV.csv")
skills_db = [
    "python",
    "sql",
    "power bi",
    "tableau",
    "statistics",
    "machine learning",
    "deep learning",
    "nlp",
    "pandas",
    "numpy",
    "scikit-learn",
    "excel",
    "jira",
    "zendesk",
    "freshdesk",
    "data analysis",
    "quality analysis",
    "customer support",
]

found_skills = [skill for skill in skills_db if skill in extract_skills(resume_text)]
missing_skills = [skill for skill in skills_db if skill not in found_skills]

print("Skills Found:")
for skill in found_skills:
    print("-", skill)

print("\nMissing Skills:")
for skill in missing_skills:
    print("-", skill)