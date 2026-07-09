def split_skills(skill_text):
    if not isinstance(skill_text, str):
        return []

    skills = skill_text.split(",")
    cleaned_skills = []

    for skill in skills:
        cleaned_skill = skill.strip().lower()
        if cleaned_skill:
            cleaned_skills.append(cleaned_skill)

    return cleaned_skills


def calculate_skill_match(user_skills, required_skills_text):
    required_skills = split_skills(required_skills_text)
    user_skill_set = set(skill.lower() for skill in user_skills)

    matched_skills = []
    missing_skills = []

    for skill in required_skills:
        if skill in user_skill_set:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    if len(required_skills) == 0:
        match_score = 0
    else:
        match_score = round(len(matched_skills) / len(required_skills) * 100)

    return {
        "match_score": match_score,
        "matched_skills": ", ".join(matched_skills),
        "missing_skills": ", ".join(missing_skills),
    }