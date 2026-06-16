"""
Project Euler - Problem 5: Smallest Multiple

2520 is the smallest number that can be divided by each of the numbers
from 1 to 10 without any remainder.

What is the smallest positive number that is evenly divisible by all of
the numbers from 1 to 20?
"""

from math import gcd


def solve():
    result = 1
    for i in range(2, 21):
        result = result * i // gcd(result, i)
    return result


if __name__ == "__main__":
    answer = solve()
    print(f"Answer: {answer}")
