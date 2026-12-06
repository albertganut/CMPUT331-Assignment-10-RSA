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
Assignment RSA Problem 2
"""


from sys import flags
from typing import List


SYMBOLS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz1234567890 !?.'


def blockSizeHack(blocks: List[int], n: int, e: int) -> str:
    """
    Hack RSA assuming a block size of 1
    """

    ciphertext_to_char = {}

    for i in range(len(SYMBOLS)):

        char = SYMBOLS[i]
        ciphertext_char = pow(i, e, n)
        ciphertext_to_char[ciphertext_char] = char

    plaintext = ""

    for block in blocks:

        plaintext += ciphertext_to_char[block]

    return plaintext    

def test():
    "Run tests"
    blocks = [2361958428825, 564784031984, 693733403745, 693733403745,2246930915779, 1969885380643]
    n = 3328101456763
    e = 1827871
    assert blockSizeHack(blocks, n, e) == "Hello."
    # TODO: test thoroughly by writing your own regression tests
    # This function is ignored in our marking

    # tests under this comment were written by Google Gemini

    # A single block returns one character, preserving case.
    assert blockSizeHack(blocks[:1], n, e) == "H"

    # Repeated blocks must produce repeated characters.
    assert blockSizeHack(blocks[2:4], n, e) == "ll"

    # Punctuation is part of the plaintext.
    assert blockSizeHack(blocks[-1:], n, e) == "."

    # The output must follow the order of the input blocks.
    reordered_blocks = [blocks[5], blocks[0], blocks[4]]
    assert blockSizeHack(reordered_blocks, n, e) == ".Ho"

    print("All Part 2 tests passed.")


if __name__ == '__main__' and not flags.interactive:
    test()
