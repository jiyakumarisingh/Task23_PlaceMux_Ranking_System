Overview

Task 23 implements the first version of the PlaceMux ranking system for search and discovery.

The system supports both sides of the marketplace:

Job Ranking for Students

Candidate Ranking for Companies

The ranking system produces measurable and explainable match scores rather than acting as a black box.

Objectives

Rank relevant jobs for students.

Rank suitable candidates for companies.

Produce a match score out of 100.

Provide plain-English explanations.

Establish a baseline before the ranking model.

Measure precision, recall and false-positive rate.

Persist experiment results.

Expose ranking through FastAPI.

Verify the implementation with automated tests.

Provide an end-to-end demo.

Project Structure

Task23_PlaceMux_Ranking_System/
│
├── data/
│   ├── students.csv
│   ├── jobs.csv
│   ├── candidates.csv
│   └── interactions.csv
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── data_loader.py
│   ├── features.py
│   ├── baseline.py
│   ├── ranking.py
│   ├── explain.py
│   ├── evaluation.py
│   └── api.py
│
├── tests/
│   ├── __init__.py
│   ├── test_ranking.py
│   ├── test_evaluation.py
│   └── test_api.py
│
├── experiments/
│   └── experiment_log.csv
│
├── main.py
├── requirements.txt
├── pytest.ini
├── .gitignore
└── README.md

Technology Stack

Python 3

pandas

NumPy

scikit-learn

FastAPI

Uvicorn

Pydantic

pytest

HTTPX

Dataset

The project uses a small interconnected real-shaped sample dataset.

students.csv

Contains:

Student ID

Name

Verified skills

Experience

Education

jobs.csv

Contains:

Job ID

Job title

Company

Required skills

Minimum experience

Category

candidates.csv

Contains candidate profiles used by the company-side ranking system.

interactions.csv

Contains relevance labels used for evaluation.

1 = relevant
0 = not relevant

Ranking Approach

Feature Space

The ranking system uses measurable matching signals.

Skill Match

Candidate skills contain verified scores, for example:

Python:0.92
SQL:0.85
Machine Learning:0.88
Pandas:0.90

Job requirements also contain required skill levels.

The system compares candidate skill scores against job requirements.

Experience Match

Candidate experience is compared with the job's minimum experience requirement.

If the candidate meets or exceeds the requirement, the experience match is 1.0.

Otherwise, the experience contribution is proportional to the candidate's experience.

Baseline

Before implementing the weighted ranking system, a simple baseline was created.

The baseline uses only skill coverage.

The baseline score represents the percentage of required skills covered by the candidate.

This provides a reference point for measuring improvement.

Ranking Model

The first version of the PlaceMux ranking system uses an explainable weighted score:

Final Match Score
=
70% Skill Match
+
30% Experience Match

Weights:

Skill Weight       = 0.70
Experience Weight  = 0.30

The final score is normalized to:

0 - 100

Job Ranking for Students

The system accepts a student and ranks available jobs.

Example:

Student: Aarav Sharma

1. Junior Data Scientist | TechNova | 100.0/100
2. Data Science Intern | DataBridge | 82.5/100
3. NLP Data Scientist | LanguageAI | 82.5/100
4. ML Engineer | AI Labs | 65.0/100
5. Data Analyst | InsightWorks | 47.5/100

Results are ordered from highest to lowest match score.

Candidate Ranking for Companies

The same ranking engine works in the reverse direction.

Example:

Job: Junior Data Scientist
Company: TechNova

1. Aarav Sharma | 100.0/100
2. Ishita Rao   | 100.0/100
3. Sara Khan    | 82.5/100
4. Kabir Gupta  | 82.5/100
5. Diya Verma   | 65.0/100

Explainability

Every ranking result includes the signals responsible for the score.

Example:

Match score: 100.0/100.
Matched skills: Python, Sql, Machine Learning, Pandas.
Skill match is 100.0%.
Experience requirement is satisfied.

Missing skills are also identified.

Example:

Missing skills: Statistics

This makes ranking decisions understandable instead of presenting a black-box score.

Minimum Match Threshold

The system uses:

MIN_MATCH_SCORE = 40.0

Results below 40.0 are filtered from the returned ranking list.

Top-K Results

The default maximum number of returned results is:

TOP_K = 5

A student receives up to five ranked jobs and a company receives up to five ranked candidates.

Evaluation

The ranking system was evaluated using the interaction relevance labels.

Metrics:

Precision

Recall

False Positive Rate

Evaluation threshold:

50.0

Baseline Results

Precision:           0.8846
Recall:              0.8519
False Positive Rate: 0.1765

Ranking Model Results

Precision:           0.8889
Recall:              0.8889
False Positive Rate: 0.1765

Comparison

Metric

Baseline

Ranking v1

Change

Precision

0.8846

0.8889

+0.0043

Recall

0.8519

0.8889

+0.0370

False Positive Rate

0.1765

0.1765

0.0000

The ranking model improves both precision and recall over the baseline while maintaining the same false-positive rate on the sample evaluation data.

Experiment Logging

Evaluation results are persisted in:

experiments/experiment_log.csv

Current experiment:

experiment,model,threshold,precision,recall,false_positive_rate
ranking_v1,baseline,50.0,0.8846,0.8519,0.1765
ranking_v1,ranking,50.0,0.8889,0.8889,0.1765

This makes experiments reproducible and comparable.

FastAPI

Start the API with:

uvicorn src.api:app --reload

Server:

http://127.0.0.1:8000

Health Check

GET /health

Example:

http://127.0.0.1:8000/health

Response:

{
  "status": "healthy",
  "service": "placemux-ranking"
}

Student Job Ranking

GET /rank/jobs/{student_id}

Example:

http://127.0.0.1:8000/rank/jobs/1

Returns:

Job ID

Job title

Company

Match score

Skill match score

Experience match

Matched skills

Missing skills

Explanation

Company Candidate Ranking

GET /rank/candidates/{job_id}

Example:

http://127.0.0.1:8000/rank/candidates/101

Returns:

Candidate ID

Candidate name

Match score

Skill match score

Experience match

Matched skills

Missing skills

Explanation

API Documentation

Interactive Swagger documentation:

http://127.0.0.1:8000/docs

Error Handling

Unknown students return:

404 Not Found

Unknown jobs return:

404 Not Found

This prevents invalid requests from silently returning incorrect ranking results.

Testing

Run the complete test suite:

pytest -v

Current result:

14 passed

Ranking Tests

tests/test_ranking.py verifies:

Jobs are returned for students.

Candidates are returned for jobs.

Match scores are between 0 and 100.

Results are sorted in descending order.

Job IDs are unique.

Candidate IDs are unique.

Result:

5 passed

Evaluation Tests

tests/test_evaluation.py verifies:

Precision calculation.

Recall calculation.

False-positive rate calculation.

Baseline evaluation.

Ranking evaluation.

Metric validity.

Result:

4 passed

API Tests

tests/test_api.py verifies:

Health endpoint.

Student job ranking endpoint.

Company candidate ranking endpoint.

Invalid student handling.

Invalid job handling.

Result:

5 passed

Complete Test Result

14 passed

End-to-End Demo

Run:

python main.py

The demo shows:

Student profile

Ranked jobs

Match scores

Explanation for the top job

Company job

Ranked candidates

Match scores

Explanation for the top candidate

Baseline metrics

Ranking metrics

Precision

Recall

False Positive Rate

Example End-to-End Flow

Student Side

Student Profile
       |
       v
Verified Skills + Experience
       |
       v
Feature Engineering
       |
       v
Skill + Experience Matching
       |
       v
Ranking Model
       |
       v
Ranked Jobs
       |
       v
Match Score + Explanation

Company Side

Job Requirements
       |
       v
Required Skills + Experience
       |
       v
Candidate Matching
       |
       v
Ranking Model
       |
       v
Ranked Candidates
       |
       v
Match Score + Explanation

Edge Case Handling

Unknown Student

Returns:

404 Not Found

Unknown Job

Returns:

404 Not Found

Low Match Scores

Matches below 40.0 are filtered from the returned results.

Missing Skills

Missing required skills are included in the missing_skills field and explanation.

Verification Evidence

The implementation was verified using:

pytest -v

Result:

14 passed

The end-to-end demo was also executed successfully:

python main.py

The demo successfully produced:

Ranked jobs for a student.

Ranked candidates for a company.

Match scores.

Plain-English explanations.

Baseline metrics.

Ranking metrics.

Definition of Done

Requirement

Status

Ranked jobs returned for a student

Complete

Ranked candidates returned for a job

Complete

Job ranking persisted and demoable

Complete

Candidate ranking persisted and demoable

Complete

Match score available

Complete

Explainable ranking reasons

Complete

Baseline implemented

Complete

Precision measured

Complete

Recall measured

Complete

False-positive rate measured

Complete

Experiment results persisted

Complete

FastAPI serving layer

Complete

Automated tests

Complete

End-to-end demo

Complete

Self-Check

Can Job Ranking be shown live?

Yes.

Run:

python main.py

or use:

GET /rank/jobs/{student_id}

Can a company see ranked candidates?

Yes.

Use:

GET /rank/candidates/{job_id}

Candidates are returned in descending order of match score.

What happens when a student does not meet the skill threshold?

The final score is calculated from skill and experience matching.

Results below the configured minimum score of 40.0 are filtered.

Missing skills are also shown in the response and explanation.

How is ranking quality measured?

Ranking quality is measured using:

Precision

Recall

False Positive Rate

The ranking model is compared with the skill-overlap baseline.

How fast is the current implementation?

The current implementation is designed for correctness and demoability on the provided sample dataset.

It performs direct dataframe-based comparisons.

For production marketplace scale, the matching layer should use the upstream search index and match-vector infrastructure to reduce unnecessary comparisons and support scalable discovery.

Limitations

This is the first version of the PlaceMux ranking system.

Current limitations:

The sample dataset is small.

Ranking is based on explicit skills and experience.

The current model is rule-based rather than a trained learning-to-rank model.

The API performs direct dataframe-based matching.

Production-scale vector search is not implemented inside this task.

Fairness and bias auditing require a larger representative dataset.

Model drift monitoring and automated retraining are outside the scope of this v1 implementation.

These should be addressed before production deployment.

Future Improvements

Potential future improvements include:

Learning-to-rank models.

Pairwise ranking.

Embedding-based skill similarity.

Vector search.

Approximate nearest-neighbour retrieval.

Search index integration.

Candidate and job freshness signals.

Marketplace feedback signals.

Segment-level evaluation.

Fairness and bias auditing.

Ranking latency monitoring.

Model drift detection.

Automated retraining pipelines.

These are intentionally outside the current v1 scope.

Running the Project

1. Create Virtual Environment

python -m venv venv

2. Activate Virtual Environment

.\venv\Scripts\Activate.ps1

3. Install Dependencies

pip install -r requirements.txt

4. Run Ranking Demo

python main.py

5. Run Tests

pytest -v

Expected:

14 passed

6. Start API

uvicorn src.api:app --reload

7. Open Swagger

http://127.0.0.1:8000/docs

Task 23 Summary

PlaceMux Task 23 delivers the first working ranking layer for search and discovery.

The system supports:

Student
   |
   v
Rank Jobs
   |
   v
Match Score + Explanation

and:

Company Job
   |
   v
Rank Candidates
   |
   v
Match Score + Explanation

The ranking approach is measurable against a baseline, evaluated using precision, recall and false-positive rate, persisted through an experiment log, exposed through FastAPI, and verified by 14 automated tests.

The evaluation shows improvement in both precision and recall over the baseline while maintaining the same false-positive rate on the sample evaluation data.

Status

Task 23 — PlaceMux Ranking System v1: COMPLETE