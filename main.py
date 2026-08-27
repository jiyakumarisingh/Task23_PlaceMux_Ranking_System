from src.data_loader import load_all_data
from src.ranking import (
    rank_jobs_for_student,
    rank_candidates_for_job,
)
from src.explain import explain_match
from src.evaluation import (
    evaluate_ranking,
    print_evaluation_report,
)


def print_header(title):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


def demo_student_job_ranking(data):
    print_header("JOB RANKING FOR STUDENT")

    student = data["students"].iloc[0]

    print(f"Student: {student['name']}")
    print(f"Education: {student['education']}")
    print(f"Experience: {student['experience_years']} years")

    results = rank_jobs_for_student(
        student,
        data["jobs"],
    )

    print("\nRanked Jobs:")
    print("-" * 70)

    for rank, (_, row) in enumerate(
        results.iterrows(),
        start=1,
    ):
        print(
            f"{rank}. {row['title']} | "
            f"{row['company']} | "
            f"Score: {row['match_score']:.1f}/100"
        )

    if not results.empty:
        print("\nWhy is the top job a match?")
        print(explain_match(results.iloc[0]))


def demo_candidate_ranking(data):
    print_header("CANDIDATE RANKING FOR COMPANY")

    job = data["jobs"].iloc[0]

    print(f"Job: {job['title']}")
    print(f"Company: {job['company']}")
    print(f"Required Experience: {job['min_experience_years']} years")

    results = rank_candidates_for_job(
        job,
        data["candidates"],
    )

    print("\nRanked Candidates:")
    print("-" * 70)

    for rank, (_, row) in enumerate(
        results.iterrows(),
        start=1,
    ):
        print(
            f"{rank}. {row['name']} | "
            f"Score: {row['match_score']:.1f}/100"
        )

    if not results.empty:
        print("\nWhy is the top candidate a match?")
        print(explain_match(results.iloc[0]))


def demo_evaluation(data):
    print_header("RANKING MODEL EVALUATION")

    report = evaluate_ranking(
        data["students"],
        data["jobs"],
        data["interactions"],
    )

    print_evaluation_report(report)


def main():
    print_header("PLACEMUX RANKING SYSTEM - TASK 23")

    data = load_all_data()

    print(
        f"Loaded {len(data['students'])} students, "
        f"{len(data['jobs'])} jobs, "
        f"{len(data['candidates'])} candidates."
    )

    demo_student_job_ranking(data)
    demo_candidate_ranking(data)
    demo_evaluation(data)

    print_header("DEMO COMPLETE")


if __name__ == "__main__":
    main()