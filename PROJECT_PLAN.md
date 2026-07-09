# F-1 Internship Skill Gap Tracker - Project Plan

## Project Goal

Build a beginner-friendly but resume-worthy Streamlit app that helps F-1 students:

- Track internship opportunities
- Compare job requirements with their current skills
- Review CPT-related reminders before applying

## Target User

F-1 international students, especially students like me who are applying for internships and need to organize job requirements, skill gaps, and visa-related reminders.

## Current Tech Stack

- Python
- Streamlit
- pandas
- CSV files
- Git / GitHub
- VS Code
- Python virtual environment (`.venv`)

## Development Rules

- Build one small feature at a time.
- Keep the MVP focused on Streamlit first.
- Do not add React, FastAPI, PostgreSQL, Docker, or OpenAI API until the Streamlit MVP is complete.
- Prefer readable beginner-friendly code.
- After each working feature:
  1. Test locally
  2. Commit changes
  3. Push to GitHub
  4. Update `DEV_LOG.md`
- Every feature should be explainable in an interview.

## Current Project Structure

```text
f1-internship-skill-gap-tracker/
  app.py
  requirements.txt
  README.md
  PROJECT_PLAN.md
  DEV_LOG.md
  data/
    jobs.csv
    profile.csv
  utils/
    skill_matcher.py
    f1_rules.py

MVP Roadmap
Day 1 - Project Setup and Basic Skill Matching

Goal: Set up the project and build the first working Streamlit page.

Tasks:

Create GitHub repository
Clone repo locally
Set up virtual environment
Install dependencies
Create initial project structure
Add sample profile.csv and jobs.csv
Load CSV files with pandas
Display data in Streamlit
Add basic skill match analysis

Status: Completed

Commit message:

Add basic skill match analysis
Day 2 - Add Job Input Form

Goal: Let users add a new internship opportunity from the Streamlit UI instead of manually editing jobs.csv.

Tasks:

Add a Streamlit form
Collect company, role, location, URL, deadline, skills, visa status, CPT needed, status, and notes
Append the new job to data/jobs.csv
Show a success message after submission
Keep skill match analysis working after adding a new job

Commit message:

Add job input form
Day 3 - Add Filtering and Sorting

Goal: Make it easier to explore tracked internships.

Tasks:

Filter jobs by application status
Filter jobs by visa status
Sort jobs by match score
Sort jobs by deadline

Commit message:

Add job filters and sorting
Day 4 - Add F-1/CPT Reminder Logic

Goal: Add rule-based reminders for F-1 students.

Tasks:

Implement reminder logic in utils/f1_rules.py
Show reminders based on CPT needed, visa status, and job type
Add disclaimer that the tool is not legal advice

Commit message:

Add F-1 CPT reminder logic
Day 5 - Add Dashboard Metrics

Goal: Add summary metrics to make the app feel like a real dashboard.

Tasks:

Total jobs tracked
Number of jobs applied
Number of interested jobs
Average match score
Top missing skills
Upcoming deadlines

Commit message:

Add dashboard metrics
Day 6 - Improve UI and Documentation

Goal: Make the project easier to understand and present.

Tasks:

Organize Streamlit sections
Improve README
Add project motivation
Add how to run locally
Add screenshots
Add technical decisions

Commit message:

Improve UI and documentation
Day 7 - Deploy First Version

Goal: Deploy the MVP online.

Tasks:

Push latest code to GitHub
Deploy to Streamlit Community Cloud
Add deployed link to README

Commit message:

Deploy Streamlit MVP
Later Features

These should wait until the Streamlit MVP is complete:

Paste job description and auto-extract skills
OpenAI API job description analysis
SQLite instead of CSV
User profile editor
Charts for missing skills
Resume bullet generator
Cold email draft generator
React/FastAPI version