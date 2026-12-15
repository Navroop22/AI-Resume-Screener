
def extract_skills(resume_text):
    # Skills our app can recognize
    available_skills = [
        "python",
        "java",
        "sql",
        "machine learning",
        "deep learning",
        "artificial intelligence",
        "data analysis",
        "pandas",
        "numpy",
        "flask",
        "html",
        "css",
        "javascript",
        "git",
        "aws",
        "cloud computing",
        "power bi",
        "excel"
    ]

    # Convert resume text to lowercase
    resume_text = resume_text.lower()

    # Find skills mentioned in the resume
    found_skills = []

    for skill in available_skills:
        if skill in resume_text:
            found_skills.append(skill.title())

    return found_skills


def compare_skills(resume_skills, job_description):
    job_skills = extract_skills(job_description)

    matching_skills = [
        skill for skill in resume_skills
        if skill in job_skills
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    if not job_skills:
        match_score = 0
    else:
        match_score = round(
            len(matching_skills) / len(job_skills) * 100
        )

    return match_score, matching_skills, missing_skills