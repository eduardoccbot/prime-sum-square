#!/usr/bin/env python3
"""
Calculate the sum of the first 235 prime numbers,
then compute the square of that sum.
"""


def is_prime(n):
    """Check if n is a prime number."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def generate_primes(count):
    """Generate the first `count` prime numbers."""
    primes = []
    n = 2
    while len(primes) < count:
        if is_prime(n):
            primes.append(n)
        n += 1
    return primes


def main():
    primes = generate_primes(235)
    total = sum(primes)
    result = total ** 2

    print(f"First 235 primes: {primes[:10]}... (showing first 10)")
    print(f"Sum of all 235 primes: {total}")
    print(f"Square of the sum: {result}")


if __name__ == "__main__":
    main()
