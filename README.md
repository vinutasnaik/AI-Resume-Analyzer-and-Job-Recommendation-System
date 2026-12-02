# AI Resume Analyzer and Job Recommendation System

## 1. Project Overview
The AI Resume Analyzer and Job Recommendation System is a Python-based application that analyzes resumes and recommends suitable job roles based on the skills mentioned in the resume.

It helps students and job seekers understand how well their resumes match different job roles and identify skills they need to improve.

## 2. Objectives
- Extract text from PDF and DOCX resumes.
- Identify technical skills from resumes.
- Recommend suitable job roles.
- Calculate resume match scores.
- Identify matched and missing skills.
- Generate a learning roadmap to improve missing skills.

## 3. Technologies Used
- Python
- Streamlit
- Pandas and NumPy
- Scikit-learn
- PyPDF
- Python-docx
- Matplotlib

## 4. Main Features
1. Resume Upload – Upload resumes in PDF or DOCX format.
2. Text Extraction – Extract text from uploaded resumes.
3. Skill Extraction – Identify technical skills.
4. Job Recommendations – Recommend suitable job roles.
5. Match Score – Calculate similarity scores.
6. Skill Gap Analysis – Display matched and missing skills.
7. Learning Roadmap – Suggest topics to learn.
8. Report Download – Download the analysis report.

## 5. Project Structure
- app.py – Main Streamlit application.
- resume_parser.py – Extracts resume text.
- text_cleaner.py – Cleans extracted text.
- skill_extractor.py – Identifies skills.
- job_matcher.py – Matches resumes with job roles.
- roadmap_generator.py – Generates learning roadmaps.
- data/ – Contains job-role and skill datasets.
- sample_resumes/ – Contains sample resumes.
- tests/ – Contains test cases.

## 6. Installation and Setup

### Step 1: Install Python
Install Python 3 on your system.

### Step 2: Install Dependencies
Open the terminal in the project folder and run:

```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
Execute:

```bash
python -m streamlit run app.py
```

### Step 4: Open the Application
Open the local URL displayed in the terminal, usually:

http://localhost:8501

## 7. How to Use
1. Open the application.
2. Upload a PDF or DOCX resume.
3. View the extracted skills.
4. Check the recommended job roles.
5. Select a job role to view its match score.
6. Review matched and missing skills.
7. View the suggested learning roadmap.
8. Download the analysis report.

## 8. Expected Outcome
The application provides resume analysis, job-role recommendations, skill-gap identification and a learning roadmap to help users improve their employability.

## 9. Disclaimer
This application provides career guidance only. Its match scores are estimates and should not be treated as automated hiring or rejection decisions.