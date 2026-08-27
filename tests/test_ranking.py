import pandas as pd

from src.data_loader import load_all_data
from src.ranking import (
    rank_jobs_for_student,
    rank_candidates_for_job,
)


def test_rank_jobs_for_student():
    data = load_all_data()

    student = data["students"].iloc[0]
    jobs = data["jobs"]

    result = rank_jobs_for_student(student, jobs)

    assert not result.empty
    assert "job_id" in result.columns
    assert "match_score" in result.columns

    assert result["match_score"].between(0, 100).all()

    assert result["match_score"].is_monotonic_decreasing


def test_rank_candidates_for_job():
    data = load_all_data()

    job = data["jobs"].iloc[0]
    candidates = data["candidates"]

    result = rank_candidates_for_job(job, candidates)

    assert not result.empty
    assert "candidate_id" in result.columns
    assert "match_score" in result.columns

    assert result["match_score"].between(0, 100).all()

    assert result["match_score"].is_monotonic_decreasing


def test_top_student_job_match():
    data = load_all_data()

    student = data["students"].iloc[0]
    jobs = data["jobs"]

    result = rank_jobs_for_student(student, jobs)

    assert result.iloc[0]["match_score"] >= result.iloc[-1]["match_score"]


def test_no_duplicate_jobs():
    data = load_all_data()

    student = data["students"].iloc[0]
    result = rank_jobs_for_student(
        student,
        data["jobs"],
    )

    assert result["job_id"].is_unique


def test_no_duplicate_candidates():
    data = load_all_data()

    job = data["jobs"].iloc[0]
    result = rank_candidates_for_job(
        job,
        data["candidates"],
    )

    assert result["candidate_id"].is_unique