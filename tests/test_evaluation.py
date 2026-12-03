import pytest
from src.evaluation import brier_score

def test_brier_score():
    predictions = [0.20, 0.80, 0.50]
    actuals = [0, 1, 0]

    assert brier_score(predictions, actuals) == pytest.approx(0.11)


def test_brier_score_rejects_different_lengths():
    with pytest.raises(ValueError):
        brier_score([0.20, 0.80], [0])


def test_brier_score_rejects_empty_lists():
    with pytest.raises(ValueError):
        brier_score([], [])