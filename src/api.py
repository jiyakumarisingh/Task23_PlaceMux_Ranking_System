from fastapi import FastAPI, HTTPException

from .data_loader import load_all_data
from .ranking import (
    rank_jobs_for_student,
    rank_candidates_for_job,
)
from .explain import explain_match


app = FastAPI(
    title="PlaceMux Ranking API",
    description="Job and candidate ranking API for PlaceMux.",
    version="1.0.0",
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "placemux-ranking",
    }


@app.get("/rank/jobs/{student_id}")
def get_ranked_jobs(student_id: int):
    """
    Return ranked jobs for a student.
    """

    data = load_all_data()

    students = data["students"]
    jobs = data["jobs"]

    student_matches = students[
        students["student_id"] == student_id
    ]

    if student_matches.empty:
        raise HTTPException(
            status_code=404,
            detail=f"Student {student_id} not found",
        )

    student = student_matches.iloc[0]

    results = rank_jobs_for_student(
        student,
        jobs,
    )

    response = []

    for _, row in results.iterrows():
        response.append(
            {
                "job_id": int(row["job_id"]),
                "title": row["title"],
                "company": row["company"],
                "match_score": float(row["match_score"]),
                "skill_match_score": float(
                    row["skill_match_score"]
                ),
                "experience_match": float(
                    row["experience_match"]
                ),
                "matched_skills": row["matched_skills"],
                "missing_skills": row["missing_skills"],
                "explanation": explain_match(row),
            }
        )

    return {
        "student_id": student_id,
        "student_name": student["name"],
        "results": response,
    }


@app.get("/rank/candidates/{job_id}")
def get_ranked_candidates(job_id: int):
    """
    Return ranked candidates for a job.
    """

    data = load_all_data()

    jobs = data["jobs"]
    candidates = data["candidates"]

    job_matches = jobs[
        jobs["job_id"] == job_id
    ]

    if job_matches.empty:
        raise HTTPException(
            status_code=404,
            detail=f"Job {job_id} not found",
        )

    job = job_matches.iloc[0]

    results = rank_candidates_for_job(
        job,
        candidates,
    )

    response = []

    for _, row in results.iterrows():
        response.append(
            {
                "candidate_id": int(row["candidate_id"]),
                "name": row["name"],
                "match_score": float(row["match_score"]),
                "skill_match_score": float(
                    row["skill_match_score"]
                ),
                "experience_match": float(
                    row["experience_match"]
                ),
                "matched_skills": row["matched_skills"],
                "missing_skills": row["missing_skills"],
                "explanation": explain_match(row),
            }
        )

    return {
        "job_id": job_id,
        "job_title": job["title"],
        "company": job["company"],
        "results": response,
    }