import random
from src.sampling import generate_sample

def test_generate_sample():
    rng = random.Random(41)

    sample = generate_sample(101, 1000, 1000, rng)

    assert len(sample) == 1000
    assert all(number % 2 == 1 for number in sample)
    assert all(101 <= number <= 1000 for number in sample)