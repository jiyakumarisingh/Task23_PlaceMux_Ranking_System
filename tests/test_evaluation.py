from src.data_loader import load_all_data
from src.evaluation import (
    calculate_metrics,
    evaluate_ranking,
)


def test_calculate_metrics():
    y_true = [1, 1, 0, 0]
    y_pred = [1, 0, 0, 0]

    metrics = calculate_metrics(y_true, y_pred)

    assert metrics["precision"] == 1.0
    assert metrics["recall"] == 0.5
    assert metrics["false_positive_rate"] == 0.0


def test_evaluate_ranking():
    data = load_all_data()

    report = evaluate_ranking(
        data["students"],
        data["jobs"],
        data["interactions"],
    )

    assert "baseline" in report
    assert "ranking" in report
    assert "details" in report


def test_required_metrics_exist():
    data = load_all_data()

    report = evaluate_ranking(
        data["students"],
        data["jobs"],
        data["interactions"],
    )

    required_metrics = {
        "precision",
        "recall",
        "false_positive_rate",
    }

    assert required_metrics.issubset(
        report["baseline"].keys()
    )

    assert required_metrics.issubset(
        report["ranking"].keys()
    )


def test_metrics_are_valid():
    data = load_all_data()

    report = evaluate_ranking(
        data["students"],
        data["jobs"],
        data["interactions"],
    )

    for model in ["baseline", "ranking"]:
        metrics = report[model]

        assert 0.0 <= metrics["precision"] <= 1.0
        assert 0.0 <= metrics["recall"] <= 1.0
        assert 0.0 <= metrics["false_positive_rate"] <= 1.0