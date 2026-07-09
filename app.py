import pandas as pd
import streamlit as st 

st.set_page_config(page_title = "F-1 Internship Skill Gap Tracker", 
                   layout = "wide")

st.title("F-1 Internship Skill Gap Tracker")

st.write( "Track internship opportunities, "
        "compare job requirements with your current skills, " 
        "and review CPT-related reminders before applying.")

st.info("Day 1 goal: load profile skills and internship data.")

profile_df = pd.read_csv("data/profile.csv")
jobs_df = pd.read_csv("data/jobs.csv")

st.subheader = ("My Current Skills")
st.dataframe(profile_df, use_container_width = True)

st.subheader = ("Internship Opportunities")
st.dataframe(jobs_df, use_container_width = True)