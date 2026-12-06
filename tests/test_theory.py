import pytest
from src.theory import estimate_prime_probability

def test_probability_is_between_zero_and_one():
    probability = estimate_prime_probability(101, 1000)

    assert 0 < probability < 1


def test_probability_decreases_across_ranges():
    first = estimate_prime_probability(101, 1000)
    second = estimate_prime_probability(1001, 10000)

    assert second < first


def test_invalid_start():
    with pytest.raises(ValueError):
        estimate_prime_probability(1, 100)


def test_invalid_steps():
    with pytest.raises(ValueError):
        estimate_prime_probability(101, 1000, steps=9)
