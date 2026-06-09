import csv
import re
from pathlib import Path
from typing import List, Tuple

try:
    import pdfplumber
except ImportError:  # pragma: no cover
    pdfplumber = None


STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "for", "from",
    "has", "have", "in", "into", "is", "it", "its", "of", "on", "or", "our",
    "that", "the", "their", "this", "to", "was", "were", "will", "with",
    "you", "your", "role", "required", "skills", "experience", "experienced",
    "professional", "summary", "work", "data", "analysis", "analyst", "scientist",
    "customer", "support", "quality", "auditing", "process", "improvement"
}

SKILL_PATTERNS = [
    "python",
    "sql",
    "excel",
    "google sheets",
    "power bi",
    "tableau",
    "pandas",
    "numpy",
    "scikit-learn",
    "statistics",
    "machine learning",
    "deep learning",
    "nlp",
    "data analysis",
    "data visualization",
    "dashboard",
    "reporting",
    "kpi",
    "jira",
    "zendesk",
    "freshdesk",
    "salesforce",
    "root cause analysis",
    "quality analysis",
    "customer support",
]


def read_text_file(file_path: str) -> str:
    path = Path(file_path)
    candidates = [path]

    if path.suffix.lower() == ".pdf":
        csv_path = path.with_suffix(".csv")
        if csv_path.exists():
            candidates.append(csv_path)
    elif path.suffix.lower() == ".csv":
        pdf_path = path.with_suffix(".pdf")
        if pdf_path.exists():
            candidates.append(pdf_path)

    for candidate in candidates:
        if not candidate.exists():
            continue

        if candidate.suffix.lower() == ".csv":
            with candidate.open("r", encoding="utf-8-sig", newline="") as file:
                reader = csv.reader(file)
                rows = []
                for row in reader:
                    if row:
                        rows.extend(cell.strip() for cell in row if cell and cell.strip())
                return " ".join(rows)

        if candidate.suffix.lower() == ".pdf":
            if pdfplumber is None:
                raise ImportError("pdfplumber is not installed")
            with pdfplumber.open(candidate) as pdf:
                text = ""
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
                return text

    raise FileNotFoundError(f"Could not read {file_path}")


def normalize_text(text: str) -> str:
    text = text.lower().replace("&", " and ")
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def tokenize(text: str) -> List[str]:
    normalized = normalize_text(text)
    if not normalized:
        return []
    return [token for token in normalized.split() if token not in STOP_WORDS]


def extract_skills(text: str) -> List[str]:
    normalized = normalize_text(text)
    found_skills = []
    for skill in SKILL_PATTERNS:
        if skill in normalized:
            found_skills.append(skill)
    return found_skills


def compute_match_score(resume_text: str, job_description: str) -> Tuple[float, List[str]]:
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)
    matched_skills = [skill for skill in job_skills if skill in resume_skills]

    if not job_skills:
        return 0.0, []

    skill_coverage = len(matched_skills) / len(job_skills)

    resume_tokens = set(tokenize(resume_text))
    job_tokens = set(tokenize(job_description))
    if resume_tokens or job_tokens:
        overlap = len(resume_tokens & job_tokens)
        union = len(resume_tokens | job_tokens)
        token_similarity = overlap / union if union else 0.0
    else:
        token_similarity = 0.0

    score = round((skill_coverage * 0.7 + token_similarity * 0.3) * 100, 2)
    if matched_skills and score < 20:
        score = 20.0
    return score, matched_skills
