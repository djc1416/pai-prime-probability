from src.experiment import run_experiment
from src.theory import estimate_prime_probability

RANGES = [
    (3, 100),
    (101, 1000),
    (1001, 10000),
    (10001, 100000),
    (100001, 1000000),
]

def main():
    results = run_experiment(RANGES)

    print("PRIME PROBABILITY EXPERIMENT")
    print("=" * 65)

    for result in results:
        start, end = result["range"]

        theoretical_probability = estimate_prime_probability(
            start, end
        )

        print(f"\nRange: {start:,} - {end:,}")
        print("-" * 40)

        print(
            f"Experimental probability: "
            f"{result['estimated_probability']:.4f}"
        )

        print(
            f"Theoretical approximation: "
            f"{theoretical_probability:.4f}"
        )

        print(
            f"Brier Score: "
            f"{result['brier_score']:.4f}"
        )

        print(
            f"Training primes: "
            f"{result['training_prime_count']}"
        )

        print(
            f"Test primes: "
            f"{result['test_prime_count']}"
        )

if __name__ == "__main__":
    main()
