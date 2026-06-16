"""
Project Euler - Problem 3: Largest Prime Factor

The prime factors of 13195 are 5, 7, 13 and 29.

What is the largest prime factor of the number 600851475143?
"""


def solve():
    n = 600851475143
    factor = 2
    while factor * factor <= n:
        while n % factor == 0:
            n //= factor
        factor += 1
    return n


if __name__ == "__main__":
    answer = solve()
    print(f"Answer: {answer}")
