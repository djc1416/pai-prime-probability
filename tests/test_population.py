import pytest
from src.population import (
    count_primes_in_range,
    exact_prime_probability,
)

def test_count_primes_in_range():
    assert count_primes_in_range(3, 100) == 24


def test_exact_prime_probability():
    assert exact_prime_probability(3, 100) == 24 / 49


def test_invalid_range():
    with pytest.raises(ValueError):
        count_primes_in_range(100, 3)


def test_invalid_start():
    with pytest.raises(ValueError):
        exact_prime_probability(1, 100)
