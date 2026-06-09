from resume_matcher import compute_match_score, read_text_file


resume_text = read_text_file("data/Sudharshan_Data_Analyst_Resume.pdf")

job_description = """
Data Scientist

Skills Required:
Python
SQL
Machine Learning
Power BI
Statistics
Data Analysis
"""

match_score, matched_skills = compute_match_score(resume_text, job_description)

print(f"Resume Match Score: {match_score:.2f}%")
print("Matched Skills:")
for skill in matched_skills:
    print("-", skill)