import random

def generate_sample(start, end, sample_size, rng):
    if start > end:
        raise ValueError("Start must be less than or equal to end.")

    if sample_size <= 0:
        raise ValueError("Sample size must be positive.")

    odd_numbers = list(range(start, end + 1, 2))

    if start % 2 == 0:
        odd_numbers = list(range(start + 1, end + 1, 2))

    if not odd_numbers:
        raise ValueError("The range must contain at least one odd number.")

    return rng.choices(odd_numbers, k=sample_size)