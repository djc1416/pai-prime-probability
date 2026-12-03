import pytest
from src.model import estimate_probability

def test_estimate_probability():
    outcomes = [1, 0, 1, 0, 0, 1, 0, 0, 0, 1]

    assert estimate_probability(outcomes) == pytest.approx(0.4)


def test_estimate_probability_all_composite():
    outcomes = [0, 0, 0, 0]

    assert estimate_probability(outcomes) == 0.0


def test_estimate_probability_all_prime():
    outcomes = [1, 1, 1, 1]

    assert estimate_probability(outcomes) == 1.0


def test_estimate_probability_rejects_empty_list():
    with pytest.raises(ValueError):
        estimate_probability([])


def test_estimate_probability_rejects_invalid_values():
    with pytest.raises(ValueError):
        estimate_probability([1, 0, 2])