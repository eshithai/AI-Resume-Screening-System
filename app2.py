from resume_matcher import compute_match_score, read_text_file, extract_skills


# Read Resume
resume_text = read_text_file("data/Sudharshan_Data_Analyst_Resume.pdf")

# Job Description
job_description = """
Data Scientist

Python
SQL
Machine Learning
Power BI
Statistics
Data Analysis
Deep Learning
NLP
"""

match_score, matched_skills = compute_match_score(resume_text, job_description)

print(f"\nResume Match Score: {match_score:.2f}%")

print("\nSkills Found:")
for skill in matched_skills:
    print("-", skill)

all_skills = extract_skills(resume_text)
print("\nResume Skills Detected:")
for skill in all_skills:
    print("-", skill)