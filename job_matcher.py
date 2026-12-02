
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def match_jobs(resume_skills, job_roles):
    if not resume_skills:
        return pd.DataFrame(
            columns=["job_role", "required_skills", "match_score"]
        )

    resume_text = " ".join(resume_skills).lower()

    job_texts = job_roles["required_skills"].fillna("").astype(str).tolist()

    documents = [resume_text] + job_texts

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity_scores = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:]
    )[0]

    results = job_roles.copy()

    results["match_score"] = (similarity_scores * 100).round(2)

    results = results.sort_values(
        by="match_score",
        ascending=False
    )

    return results.reset_index(drop=True)


def analyze_skill_gap(resume_skills, job_roles, selected_role):
    selected_job = job_roles[
        job_roles["job_role"].str.lower() == selected_role.lower()
    ]

    if selected_job.empty:
        return [], []

    required = [
        skill.strip().lower()
        for skill in selected_job.iloc[0]["required_skills"].split(",")
    ]

    resume_skills = [skill.lower() for skill in resume_skills]

    found = [skill for skill in required if skill in resume_skills]

    missing = [skill for skill in required if skill not in resume_skills]

    return found, missing
