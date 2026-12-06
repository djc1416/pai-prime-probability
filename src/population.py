def count_primes_in_range(start, end):
    if start > end:
        raise ValueError("Start must be less than or equal to end.")

    if start < 2:
        raise ValueError("Start must be at least 2.")

    is_prime = [True] * (end + 1)
    is_prime[0] = False
    is_prime[1] = False

    for number in range(2, int(end ** 0.5) + 1):
        if is_prime[number]:
            for multiple in range(number * number, end + 1, number):
                is_prime[multiple] = False

    return sum(is_prime[start:end + 1])

def exact_prime_probability(start, end):
    if start > end:
        raise ValueError("Start must be less than or equal to end.")

    if start < 3:
        raise ValueError("Start must be at least 3.")

    first_odd = start if start % 2 != 0 else start + 1

    odd_count = len(range(first_odd, end + 1, 2))

    if odd_count == 0:
        raise ValueError("The interval must contain odd numbers.")

    prime_count = count_primes_in_range(start, end)

    if start <= 2 <= end:
        prime_count -= 1

    return prime_count / odd_count
