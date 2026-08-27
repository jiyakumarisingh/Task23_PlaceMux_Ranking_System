import pandas as pd
from sklearn.metrics import precision_score, recall_score, confusion_matrix

from .baseline import baseline_score
from .ranking import calculate_match_score
from .config import BASE_DIR



def calculate_metrics(y_true, y_pred):
    """
    Calculate precision, recall and false-positive rate.
    """

    precision = precision_score(
        y_true,
        y_pred,
        zero_division=0,
    )

    recall = recall_score(
        y_true,
        y_pred,
        zero_division=0,
    )

    tn, fp, fn, tp = confusion_matrix(
        y_true,
        y_pred,
        labels=[0, 1],
    ).ravel()

    false_positive_rate = (
        fp / (fp + tn)
        if (fp + tn) > 0
        else 0.0
    )

    return {
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "false_positive_rate": round(false_positive_rate, 4),
    }


def evaluate_ranking(
    students: pd.DataFrame,
    jobs: pd.DataFrame,
    interactions: pd.DataFrame,
    threshold: float = 50.0,
):
    """
    Evaluate baseline and ranking system using
    held-out relevance labels.

    For every student-job pair:
    relevant = ground-truth label
    predicted = whether model score meets threshold
    """

    records = []

    for _, interaction in interactions.iterrows():

        student_id = interaction["student_id"]
        job_id = interaction["job_id"]
        relevant = int(interaction["relevant"])

        student = students[
            students["student_id"] == student_id
        ].iloc[0]

        job = jobs[
            jobs["job_id"] == job_id
        ].iloc[0]

        baseline = baseline_score(
            student,
            job,
        )

        ranking_score, _ = calculate_match_score(
            student,
            job,
        )

        records.append(
            {
                "student_id": student_id,
                "job_id": job_id,
                "relevant": relevant,
                "baseline_score": baseline,
                "ranking_score": ranking_score,
            }
        )

    results = pd.DataFrame(records)

    baseline_predictions = (
        results["baseline_score"] >= threshold
    ).astype(int)

    ranking_predictions = (
        results["ranking_score"] >= threshold
    ).astype(int)

    baseline_metrics = calculate_metrics(
        results["relevant"],
        baseline_predictions,
    )

    ranking_metrics = calculate_metrics(
        results["relevant"],
        ranking_predictions,
    )

    return {
        "baseline": baseline_metrics,
        "ranking": ranking_metrics,
        "details": results,
    }


def print_evaluation_report(report):
    """
    Print a readable evaluation report.
    """

    print("=" * 70)
    print("PLACEMUX RANKING EVALUATION")
    print("=" * 70)

    print("\nBASELINE")
    print("-" * 70)

    for metric, value in report["baseline"].items():
        print(f"{metric}: {value:.4f}")

    print("\nRANKING MODEL")
    print("-" * 70)

    for metric, value in report["ranking"].items():
        print(f"{metric}: {value:.4f}")

    print("\nCOMPARISON")
    print("-" * 70)

    for metric in report["baseline"]:
        baseline = report["baseline"][metric]
        ranking = report["ranking"][metric]

        improvement = ranking - baseline

        print(
            f"{metric}: "
            f"baseline={baseline:.4f}, "
            f"ranking={ranking:.4f}, "
            f"change={improvement:+.4f}"
        )

def save_experiment_result(report, threshold=50.0):
    """
    Save baseline and ranking evaluation results
    to the experiment log.
    """

    log_file = BASE_DIR / "experiments" / "experiment_log.csv"

    rows = []

    for model_name in ["baseline", "ranking"]:
        metrics = report[model_name]

        rows.append(
            {
                "experiment": "ranking_v1",
                "model": model_name,
                "threshold": threshold,
                "precision": metrics["precision"],
                "recall": metrics["recall"],
                "false_positive_rate": metrics["false_positive_rate"],
            }
        )

    log_df = pd.DataFrame(rows)

    if log_file.exists() and log_file.stat().st_size > 0:
        existing = pd.read_csv(log_file)

        log_df = pd.concat(
            [existing, log_df],
            ignore_index=True,
        )

    log_df.to_csv(log_file, index=False)



