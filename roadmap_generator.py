
def generate_roadmap(missing_skills):
    learning_resources = {
        "machine learning": "Study supervised and unsupervised ML algorithms.",
        "scikit-learn": "Practise building ML models using Scikit-learn.",
        "tensorflow": "Learn neural networks using TensorFlow.",
        "pytorch": "Practise deep learning using PyTorch.",
        "fastapi": "Learn REST API development using FastAPI.",
        "docker": "Learn containerization using Docker.",
        "pandas": "Practise data manipulation using Pandas.",
        "numpy": "Learn numerical computing using NumPy.",
        "sql": "Practise SQL queries and database management.",
        "python": "Strengthen Python programming fundamentals.",
        "deep learning": "Study neural networks and deep learning concepts.",
        "nlp": "Learn Natural Language Processing fundamentals.",
        "rest api": "Learn REST API design and development.",
        "aws": "Explore cloud computing using AWS.",
        "azure": "Explore cloud computing using Microsoft Azure.",
        "power bi": "Practise creating interactive Power BI dashboards.",
        "excel": "Improve spreadsheet analysis using Excel.",
        "git": "Learn version control using Git."
    }

    roadmap = []

    for index, skill in enumerate(missing_skills, start=1):
        skill_name = skill.lower()

        activity = learning_resources.get(
            skill_name,
            f"Study {skill} concepts and complete a practical project."
        )

        roadmap.append({
            "week": index,
            "skill": skill,
            "activity": activity
        })

    return roadmap
