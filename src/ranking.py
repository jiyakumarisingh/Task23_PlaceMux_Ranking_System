import pandas as pd

from .config import TOP_K, MIN_MATCH_SCORE
from .features import build_match_features


SKILL_WEIGHT = 0.70
EXPERIENCE_WEIGHT = 0.30


def calculate_match_score(
    candidate: pd.Series,
    job: pd.Series,
) -> tuple[float, dict]:

    features = build_match_features(candidate, job)

    skill_score = features["skill_match_score"]
    experience_score = features["experience_match"] * 100

    final_score = (
        skill_score * SKILL_WEIGHT
        + experience_score * EXPERIENCE_WEIGHT
    )

    return round(final_score, 2), features


def rank_jobs_for_student(
    student: pd.Series,
    jobs: pd.DataFrame,
    top_k: int = TOP_K,
) -> pd.DataFrame:

    results = []

    for _, job in jobs.iterrows():

        score, features = calculate_match_score(
            student,
            job,
        )

        results.append(
            {
                "job_id": int(job["job_id"]),
                "title": job["title"],
                "company": job["company"],
                "match_score": score,
                "skill_match_score": features["skill_match_score"],
                "experience_match": features["experience_match"],
                "matched_skills": features["matched_skills"],
                "missing_skills": features["missing_skills"],
            }
        )

    result_df = pd.DataFrame(results)

    result_df = result_df.sort_values(
        by="match_score",
        ascending=False,
    ).reset_index(drop=True)

    return result_df[
        result_df["match_score"] >= MIN_MATCH_SCORE
    ].head(top_k)


def rank_candidates_for_job(
    job: pd.Series,
    candidates: pd.DataFrame,
    top_k: int = TOP_K,
) -> pd.DataFrame:

    results = []

    for _, candidate in candidates.iterrows():

        score, features = calculate_match_score(
            candidate,
            job,
        )

        results.append(
            {
                "candidate_id": int(candidate["candidate_id"]),
                "name": candidate["name"],
                "match_score": score,
                "skill_match_score": features["skill_match_score"],
                "experience_match": features["experience_match"],
                "matched_skills": features["matched_skills"],
                "missing_skills": features["missing_skills"],
            }
        )

    result_df = pd.DataFrame(results)

    result_df = result_df.sort_values(
        by="match_score",
        ascending=False,
    ).reset_index(drop=True)

    return result_df[
        result_df["match_score"] >= MIN_MATCH_SCORE
    ].head(top_k)