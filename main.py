import csv
from pathlib import Path

from src.experiment import run_experiment
from src.theory import estimate_prime_probability
from src.population import exact_prime_probability

RANGES = [
    (3, 100),
    (101, 1000),
    (1001, 10000),
    (10001, 100000),
    (100001, 1000000),
]


def save_results(results):
    output_path = Path(
        "data/processed/prime_probability_results.csv"
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "range_start",
        "range_end",
        "training_size",
        "test_size",
        "training_prime_count",
        "test_prime_count",
        "experimental_probability",
        "theoretical_probability",
        "exact_probability",
        "absolute_difference",
        "brier_score",
    ]

    with output_path.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for result in results:
            start, end = result["range"]

            experimental = result["estimated_probability"]

            theoretical = estimate_prime_probability(
                start, end
            )

            exact = exact_prime_probability(
                start, end
            )

            writer.writerow({
                "range_start": start,
                "range_end": end,
                "training_size": 800,
                "test_size": 200,
                "training_prime_count": result["training_prime_count"],
                "test_prime_count": result["test_prime_count"],
                "experimental_probability": experimental,
                "theoretical_probability": theoretical,
                "exact_probability": exact,
                "absolute_difference": abs(
                    experimental - exact
                ),
                "brier_score": result["brier_score"],
            })

    print(f"\nResults saved to: {output_path}")


def main():
    results = run_experiment(RANGES)

    print("PRIME PROBABILITY EXPERIMENT")
    print("=" * 75)

    for result in results:
        start, end = result["range"]

        experimental = result["estimated_probability"]

        theoretical = estimate_prime_probability(
            start, end
        )

        exact = exact_prime_probability(
            start, end
        )

        difference = abs(experimental - exact)

        print(f"\nRange: {start:,} - {end:,}")
        print("-" * 50)

        print(
            f"Experimental probability: "
            f"{experimental:.4%}"
        )

        print(
            f"Theoretical approximation: "
            f"{theoretical:.4%}"
        )

        print(
            f"Exact population probability: "
            f"{exact:.4%}"
        )

        print(
            f"Experimental vs. exact difference: "
            f"{difference:.4%}"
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

    save_results(results)

if __name__ == "__main__":
    main()
