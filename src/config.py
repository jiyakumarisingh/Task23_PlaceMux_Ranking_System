from pathlib import Path


# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Data directory
DATA_DIR = BASE_DIR / "data"

# Dataset paths
STUDENTS_FILE = DATA_DIR / "students.csv"
JOBS_FILE = DATA_DIR / "jobs.csv"
CANDIDATES_FILE = DATA_DIR / "candidates.csv"
INTERACTIONS_FILE = DATA_DIR / "interactions.csv"


# Ranking configuration
SKILL_THRESHOLD = 0.60
TOP_K = 5

# Minimum acceptable match score
MIN_MATCH_SCORE = 40.0