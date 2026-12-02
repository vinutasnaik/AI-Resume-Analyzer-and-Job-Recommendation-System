
import streamlit as st
import pandas as pd

from resume_parser import extract_resume_text
from text_cleaner import clean_text
from skill_extractor import extract_skills, get_all_skills
from job_matcher import match_jobs, analyze_skill_gap
from roadmap_generator import generate_roadmap


# Page configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# Application heading
st.title("📄 AI Resume Analyzer")
st.write(
    "Upload your resume to analyse your skills, "
    "discover suitable job roles and identify skill gaps."
)

st.divider()

# Resume upload
st.subheader("1. Upload Your Resume")

uploaded_file = st.file_uploader(
    "Choose your resume",
    type=["pdf", "docx"]
)

if uploaded_file is not None:

    try:
        # Extract resume text
        raw_text = extract_resume_text(uploaded_file)

        if not raw_text.strip():
            st.error(
                "No text could be extracted. "
                "Please upload a text-based PDF or DOCX."
            )
            st.stop()

        # Clean resume text
        cleaned_text = clean_text(raw_text)

        st.success("Resume uploaded and processed successfully!")

        # Display extracted text
        with st.expander("View extracted resume text"):
            st.text(raw_text)

        # Extract skills
        st.subheader("2. Skills Identified")

        found_skills = extract_skills(cleaned_text)
        all_skills = get_all_skills(found_skills)

        if all_skills:
            st.write(f"Total skills identified: **{len(all_skills)}**")

            for category, skills in found_skills.items():
                if skills:
                    st.markdown(f"**{category}**")
                    st.write(", ".join(skills))
        else:
            st.warning("No matching skills were detected.")

        # Job recommendations
        st.divider()
        st.subheader("3. Job Recommendations")

        recommendations = match_jobs(all_skills, pd.read_csv("data/job_roles.csv"))

        st.write("Your top three recommended job roles:")

        st.dataframe(
            recommendations.head(3)[
                ["job_role", "match_score"]
            ],
            use_container_width=True,
            hide_index=True
        )

        # Match score chart
        st.subheader("Job Role Match Scores")

        chart_data = recommendations.set_index(
            "job_role"
        )[["match_score"]]

        st.bar_chart(chart_data)

        st.caption(
            "Match scores represent TF-IDF cosine similarity, "
            "not hiring probability."
        )

        # Target role selection
        st.divider()
        st.subheader("4. Skill Gap Analysis")

        jobs = pd.read_csv("data/job_roles.csv")

        selected_role = st.selectbox(
            "Select your target job role",
            jobs["job_role"].tolist()
        )


        matched, missing = analyze_skill_gap(
        all_skills,
        jobs,
        selected_role
        )

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### ✅ Skills Found")
            if matched:
                for skill in matched:
                    st.write("•", skill.title())
            else:
                st.write("No matching skills found.")

        with col2:
            st.markdown("### ❌ Missing Skills")
            if missing:
                for skill in missing:
                    st.write("•", skill.title())
            else:
                st.success("All required skills were detected!")

        # Learning roadmap
        st.divider()
        st.subheader("5. Your Learning Roadmap")

        roadmap = generate_roadmap(missing)

        if roadmap:
            for item in roadmap:
                st.markdown(
                    f"**Week {item['week']}: "
                    f"{item['skill']}**"
                )
                st.write(item["activity"])
        else:
            st.success(
                "You have all the skills listed for this role!"
            )

        # Download report
        st.divider()
        st.subheader("6. Download Your Analysis")

        
        roadmap_text = "\n".join(
            [
                f"Week {item['week']}: {item['skill']}\n"
                f"  Activity: {item['activity']}"
                for item in roadmap
            ]
        )

        if not roadmap_text:
            roadmap_text = "No missing skills identified."

        report = f"""
==================================================
              AI RESUME ANALYSIS REPORT
==================================================

RESUME INFORMATION
------------------
Resume Name: {uploaded_file.name}

DETECTED SKILLS
---------------
Total Skills: {len(all_skills)}

{', '.join(skill.title() for skill in all_skills)}

TOP JOB RECOMMENDATIONS
-----------------------
{recommendations.head(3).to_string(index=False)}

TARGET JOB ROLE
---------------
{selected_role}

SKILL GAP ANALYSIS
------------------
Skills Found:
{', '.join(skill.title() for skill in matched) or 'None'}

Missing Skills:
{', '.join(skill.title() for skill in missing) or 'None'}

PERSONALIZED LEARNING ROADMAP
-----------------------------
{roadmap_text}

==================================================
           END OF ANALYSIS REPORT
==================================================
"""


        st.download_button(
            label="Download Analysis Report",
            data=report,
            file_name="resume_analysis.txt",
            mime="text/plain"
        )

    except Exception as e:
        st.error(f"An error occurred: {e}")

else:
    st.info("Please upload a PDF or DOCX resume to begin.")
