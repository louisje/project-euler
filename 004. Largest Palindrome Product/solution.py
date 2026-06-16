"""
Project Euler - Problem 4: Largest Palindrome Product

A palindromic number reads the same both ways. The largest palindrome made
from the product of two 2-digit numbers is 9009 = 91 × 99.

Find the largest palindrome made from the product of two 3-digit numbers.
"""


def solve():
    largest = 0
    for i in range(999, 99, -1):
        for j in range(i, 99, -1):
            product = i * j
            if product <= largest:
                break
            if str(product) == str(product)[::-1]:
                largest = product
    return largest


if __name__ == "__main__":
    answer = solve()
    print(f"Answer: {answer}")
