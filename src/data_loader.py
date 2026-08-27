import pandas as pd

from .config import (
    STUDENTS_FILE,
    JOBS_FILE,
    CANDIDATES_FILE,
    INTERACTIONS_FILE,
)


def load_students() -> pd.DataFrame:
    """Load student profiles."""
    return pd.read_csv(STUDENTS_FILE)


def load_jobs() -> pd.DataFrame:
    """Load job listings."""
    return pd.read_csv(JOBS_FILE)


def load_candidates() -> pd.DataFrame:
    """Load candidate profiles."""
    return pd.read_csv(CANDIDATES_FILE)


def load_interactions() -> pd.DataFrame:
    """Load relevance labels used for evaluation."""
    return pd.read_csv(INTERACTIONS_FILE)


def load_all_data():
    """Load all datasets."""
    return {
        "students": load_students(),
        "jobs": load_jobs(),
        "candidates": load_candidates(),
        "interactions": load_interactions(),
    }