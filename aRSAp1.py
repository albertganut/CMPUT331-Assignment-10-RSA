#!/usr/bin/env python3

# ---------------------------------------------------------------
#
# CMPUT 331 Student Submission License
# Version 1.0
# Copyright 2026 Albert Ganut
#
# Redistribution is forbidden in all circumstances. Use of this software
# without explicit authorization from the author is prohibited.
#
# This software was produced as a solution for an assignment in the course
# CMPUT 331 - Computational Cryptography at the University of
# Alberta, Canada. This solution is confidential and remains confidential
# after it is submitted for grading.
#
# Copying any part of this solution without including this copyright notice
# is illegal.
#
# If any portion of this software is included in a solution submitted for
# grading at an educational institution, the submitter will be subject to
# the sanctions for plagiarism at that institution.
#
# If this software is found in any public website or public repository, the
# person finding it is kindly requested to immediately report, including
# the URL or other repository locating information, to the following email
# address:
#
#          gkondrak <at> ualberta.ca
#
# ---------------------------------------------------------------

"""
Assignment RSA Problem 1
"""


import math
from sys import flags
from typing import Tuple

def finitePrimeHack(t: int, n: int, e: int) -> Tuple[int, int, int]:
    """
    Hack RSA assuming there are no primes larger than t
    """

    limit = min(t, math.isqrt(n)) # the smallest factor can't be past sqrt(n), so we seartch up to the smaller of t and floor(sqrt(n)) 

    smaller_prime = None

    # if n is even and is within the search limit then we record it as a smaller factor
    # if n is odd, we try using divisors of 3
    if n % 2 == 0 and 2 <= limit:
        smaller_prime = 2
    else:
        for candidate in range(3, limit + 1, 2):
            # stop at first divisor because if composite, then a smaller would have already been found
            if n % candidate == 0:
                smaller_prime = candidate
                break
    # if there are no prime factors of n that are less than or equal to t, we raise a ValueError
    if smaller_prime is None:
        raise ValueError(f"Could not find a prime factor of {n} that is less than or equal to {t}")

    bigger_prime = n // smaller_prime
    eulers_totient = (smaller_prime - 1) * (bigger_prime - 1)
    private_exponent = pow(e, -1, eulers_totient)

    return (smaller_prime, bigger_prime, private_exponent)

def test():
    "Run tests"
    assert finitePrimeHack(100, 493, 5) == (17, 29, 269)
    # TODO: test thoroughly by writing your own regression tests
    # This function is ignored in our marking

    # tests written under this comment were written by Google Gemini
    from time import perf_counter

    # Starter example.
    assert finitePrimeHack(100, 493, 5) == (17, 29, 269)

    # Even modulus: 14 = 2 * 7.
    assert finitePrimeHack(7, 14, 5) == (2, 7, 5)

    # Larger handout example: check both the result and runtime.
    start = perf_counter()
    result = finitePrimeHack(2 ** 16, 2604135181, 1451556085)
    elapsed = perf_counter() - start

    assert result == (48533, 53657, 60765), f"Unexpected result: {result}"
    assert elapsed < 1.0, f"Exceeded the one-second limit: {elapsed:.3f}s"

    print(f"All tests passed. Larger example took {elapsed:.3f}s.")


if __name__ == '__main__' and not flags.interactive:
    test()
