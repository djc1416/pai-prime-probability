import math

def estimate_prime_probability(start, end, steps=10000):
    if start <= 1:
        raise ValueError("Start must be greater than 1.")

    if start >= end:
        raise ValueError("Start must be less than end.")

    if steps <= 0 or steps % 2 != 0:
        raise ValueError("Steps must be a positive even number.")

    first_odd = start if start % 2 != 0 else start + 1
    odd_numbers = range(first_odd, end + 1, 2)
    odd_count = len(odd_numbers)

    if odd_count == 0:
        raise ValueError("The interval must contain odd numbers.")

    width = (end - start) / steps

    total = 1 / math.log(start) + 1 / math.log(end)

    for i in range(1, steps):
        x = start + i * width
        coefficient = 4 if i % 2 != 0 else 2
        total += coefficient / math.log(x)

    integral_estimate = (width / 3) * total

    return integral_estimate / odd_count
