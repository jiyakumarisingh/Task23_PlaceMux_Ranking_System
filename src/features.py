import pandas as pd


def parse_skills(skill_string: str) -> dict:
    """
    Convert skill string into a dictionary.

    Example:
    'Python:0.90;SQL:0.80'
    becomes:
    {'python': 0.90, 'sql': 0.80}
    """
    if not isinstance(skill_string, str) or not skill_string.strip():
        return {}

    skills = {}

    for item in skill_string.split(";"):
        item = item.strip()

        if ":" not in item:
            continue

        skill, score = item.rsplit(":", 1)

        try:
            skills[skill.strip().lower()] = float(score)
        except ValueError:
            continue

    return skills


def calculate_skill_match(
    candidate_skills: dict,
    required_skills: dict,
) -> dict:
    """
    Calculate skill matching features between a candidate
    and a job.
    """

    if not required_skills:
        return {
            "skill_match_score": 0.0,
            "matched_skills": [],
            "missing_skills": [],
            "skill_coverage": 0.0,
        }

    matched_skills = []
    missing_skills = []

    total_match = 0.0

    for skill, required_score in required_skills.items():

        candidate_score = candidate_skills.get(skill, 0.0)

        if candidate_score >= required_score:
            matched_skills.append(skill)
            total_match += 1.0

        elif candidate_score > 0:
            matched_skills.append(skill)
            total_match += min(candidate_score / required_score, 1.0)

        else:
            missing_skills.append(skill)

    skill_coverage = total_match / len(required_skills)

    return {
        "skill_match_score": round(skill_coverage * 100, 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "skill_coverage": round(skill_coverage, 4),
    }


def build_match_features(
    candidate: pd.Series,
    job: pd.Series,
) -> dict:
    """
    Build matching features for one candidate-job pair.
    """

    candidate_skills = parse_skills(candidate["verified_skills"])
    required_skills = parse_skills(job["required_skills"])

    skill_features = calculate_skill_match(
        candidate_skills,
        required_skills,
    )

    candidate_experience = float(candidate["experience_years"])
    required_experience = float(job["min_experience_years"])

    if required_experience == 0:
        experience_match = 1.0
    else:
        experience_match = min(
            candidate_experience / required_experience,
            1.0,
        )

    return {
        **skill_features,
        "candidate_experience": candidate_experience,
        "required_experience": required_experience,
        "experience_match": round(experience_match, 4),
    }