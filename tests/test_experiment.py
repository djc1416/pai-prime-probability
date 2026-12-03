from src.experiment import run_experiment

def test_run_experiment():
    results = run_experiment(
        ranges=[(3, 100)],
        train_size=20,
        test_size=10,
        seed=41,
    )

    assert len(results) == 1
    assert results[0]["range"] == (3, 100)
    assert 0 <= results[0]["estimated_probability"] <= 1
    assert 0 <= results[0]["brier_score"] <= 1


def test_run_experiment_is_reproducible():
    first_run = run_experiment(
        ranges=[(3, 100)],
        train_size=20,
        test_size=10,
        seed=41,
    )

    second_run = run_experiment(
        ranges=[(3, 100)],
        train_size=20,
        test_size=10,
        seed=41,
    )

    assert first_run == second_run


def test_run_experiment_with_multiple_ranges():
    results = run_experiment(
        ranges=[(3, 100), (101, 1000)],
        train_size=20,
        test_size=10,
        seed=41,
    )

    assert len(results) == 2
