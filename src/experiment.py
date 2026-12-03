import random

from src.prime import is_prime
from src.sampling import generate_sample
from src.model import estimate_probability
from src.evaluation import brier_score

def run_experiment(ranges, train_size=800, test_size=200, seed=41):
    rng = random.Random(seed)
    results = []

    for start, end in ranges:
        training_sample = generate_sample(
            start, end, train_size, rng
        )

        test_sample = generate_sample(
            start, end, test_size, rng
        )

        training_outcomes = [
            int(is_prime(number))
            for number in training_sample
        ]

        test_outcomes = [
            int(is_prime(number))
            for number in test_sample
        ]

        estimated_probability = estimate_probability(
            training_outcomes
        )

        predictions = [
            estimated_probability
        ] * len(test_outcomes)

        score = brier_score(predictions, test_outcomes)

        results.append({
            "range": (start, end),
            "estimated_probability": estimated_probability,
            "brier_score": score,
            "training_prime_count": sum(training_outcomes),
            "test_prime_count": sum(test_outcomes),
        })

    return results
