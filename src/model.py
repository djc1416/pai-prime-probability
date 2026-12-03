def estimate_probability(outcomes):
    if not outcomes:
        raise ValueError("Outcomes cannot be empty.")

    if any(outcome not in (0, 1) for outcome in outcomes):
        raise ValueError("Outcomes must contain only 0 and 1.")

    prime_count = sum(outcomes)
    total_count = len(outcomes)

    return prime_count / total_count