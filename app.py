import pandas as pd
import streamlit as st 

from utils.skill_matcher import calculate_skill_match

st.set_page_config(page_title = "F-1 Internship Skill Gap Tracker", 
                   layout = "wide")

st.title("F-1 Internship Skill Gap Tracker")

st.write( "Track internship opportunities, "
        "compare job requirements with your current skills, " 
        "and review CPT-related reminders before applying.")

st.info("Day 2 goal: enter skills manually "
        "and compare them with internship requirements.")


user_skills_input = st.text_input(
    "Enter your current skills, separated by commas",
    "Python, pandas, Git"
)

user_skills = [
    skill.strip().lower()
    for skill in user_skills_input.split(",")
    if skill.strip() != ""
]

st.write("Your skills: ", user_skills)

profile_df = pd.read_csv("data/profile.csv")
jobs_df = pd.read_csv("data/jobs.csv")


st.subheader("Saved Skills From Profile CSV")
st.dataframe(profile_df, width = "stretch")

st.subheader("Internship Opportunities")
st.dataframe(jobs_df, width = "stretch")

match_results = []

for _, job in jobs_df.iterrows():
    result = calculate_skill_match(user_skills, job["required_skills"])

    match_results.append(
        {
            "company": job["company"],
            "role": job["role"],
            "match_score": result["match_score"],
            "matched_skills": result["matched_skills"],
            "missing_skills": result["missing_skills"],
        }
    )

match_df = pd.DataFrame(match_results)

st.subheader("Skill Match Analysis")
st.dataframe(match_df, width="stretch")

st.subheader("Detailed Match Results")

for _,row in match_df.iterrows():
    st.markdown(f"### {row['company']} - {row['role']}")
    
    st.write(f"Match Score: {row["match_score"]}%")
    st.progress(row["match_score"] / 100)
    
    if row["match_score"] >= 70:
        st.success("Strong Match: You are close to ready for this role.")
    elif row["match_score"] >= 40:
        st.warning("Medium Match: You have some important skills, " \
            "but should improve the missing ones.")
    else:
        st.error("Low Match: This role requires more preparation.")

    st.write(f"Matched Skills: {row['matched_skills']}")
    st.write(f"Missing Skills: {row['missing_skills']}")

    st.divider()