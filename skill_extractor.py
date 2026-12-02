
import re

SKILL_DICTIONARY = {
    "Programming Languages": [
        "python", "java", "javascript", "c++", "c#",
        "php", "ruby", "go", "kotlin", "swift",
        "typescript", "r", "scala"
    ],

    "Databases": [
        "sql", "mysql", "postgresql", "mongodb",
        "sqlite", "oracle", "redis", "firebase"
    ],

    "Data Science and Machine Learning": [
        "machine learning", "deep learning", "pandas",
        "numpy", "scikit-learn", "tensorflow", "pytorch",
        "nlp", "data analysis", "matplotlib", "seaborn",
        "data visualization", "statistics", "keras"
    ],

    "Web Development": [
        "html", "css", "react", "node.js",
        "django", "flask", "fastapi", "streamlit",
        "angular", "bootstrap", "rest api"
    ],

    "Tools and Technologies": [
        "git", "github", "docker", "aws",
        "azure", "power bi", "excel", "tableau",
        "apis", "mlflow", "rag", "llm",
        "transformers", "hugging face", "opencv",
        "cnn", "yolo", "linux"
    ]
}


def extract_skills(text):
    text = text.lower()
    found_skills = {}

    for category, skills in SKILL_DICTIONARY.items():
        detected = []

        for skill in skills:
            pattern = r"(?<![a-z0-9])" + re.escape(skill.lower()) + r"(?![a-z0-9])"

            if re.search(pattern, text):
                detected.append(skill)

        found_skills[category] = detected

    return found_skills


def get_all_skills(found_skills):
    all_skills = []

    for skills in found_skills.values():
        all_skills.extend(skills)

    return all_skills
