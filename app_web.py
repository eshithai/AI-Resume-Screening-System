import os
from flask import Flask, render_template_string, request, redirect, url_for
from resume_matcher import compute_match_score, read_text_file

app = Flask(__name__)

HTML = """
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>Resume Screening App</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 900px; margin: 40px auto; padding: 0 20px; }
    .card { border: 1px solid #ddd; padding: 20px; border-radius: 8px; margin-bottom: 20px; }
    input, textarea { width: 100%; padding: 10px; margin-top: 8px; }
    button { padding: 10px 16px; margin-top: 10px; }
    pre { background: #f7f7f7; padding: 10px; border-radius: 6px; white-space: pre-wrap; }
  </style>
</head>
<body>
  <h1>Resume Screening App</h1>
  <div class="card">
    <form method="post" enctype="multipart/form-data">
      <label>Upload Resume</label>
      <input type="file" name="resume" required>
      <label>Job Description</label>
      <textarea name="job_description" rows="8" placeholder="Paste the job description here">Data Scientist\n\nSkills Required:\nPython\nSQL\nMachine Learning\nPower BI\nStatistics\nData Analysis</textarea>
      <button type="submit">Analyze Resume</button>
    </form>
  </div>

  {% if result %}
  <div class="card">
    <h2>Result</h2>
    <p><strong>Match Score:</strong> {{ result.score }}%</p>
    <p><strong>Matched Skills:</strong></p>
    <ul>
      {% for skill in result.matched_skills %}
      <li>{{ skill }}</li>
      {% endfor %}
    </ul>
  </div>
  {% endif %}
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        uploaded_file = request.files.get("resume")
        job_description = request.form.get("job_description", "")

        if uploaded_file and uploaded_file.filename:
            upload_path = os.path.join("uploads", uploaded_file.filename)
            os.makedirs("uploads", exist_ok=True)
            uploaded_file.save(upload_path)
            resume_text = read_text_file(upload_path)
            score, matched_skills = compute_match_score(resume_text, job_description)
            result = {"score": score, "matched_skills": matched_skills}

    return render_template_string(HTML, result=result)


if __name__ == "__main__":
    app.run(debug=True)
