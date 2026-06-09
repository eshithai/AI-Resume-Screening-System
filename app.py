from resume_matcher import read_text_file


resume1 = read_text_file("data/Sudharshan_CV.pdf")
resume2 = read_text_file("data/Sudharshan_Data_Analyst_Resume.pdf")

print("===== Resume 1 =====")
print(resume1[:1000])

print("\n===== Resume 2 =====")
print(resume2[:1000])