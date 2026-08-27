import pandas as pd

from .features import build_match_features


def baseline_score(candidate: pd.Series, job: pd.Series) -> float:
    """
    Simple baseline score based only on skill coverage.
    """

    features = build_match_features(candidate, job)

    return features["skill_match_score"]


def rank_jobs_baseline(
    student: pd.Series,
    jobs: pd.DataFrame,
) -> pd.DataFrame:
    """
    Rank jobs for a student using the baseline approach.
    """

    results = []

    for _, job in jobs.iterrows():

        score = baseline_score(student, job)

        results.append(
            {
                "job_id": job["job_id"],
                "title": job["title"],
                "company": job["company"],
                "score": round(score, 2),
            }
        )

    result_df = pd.DataFrame(results)

    return result_df.sort_values(
        by="score",
        ascending=False,
    ).reset_index(drop=True)