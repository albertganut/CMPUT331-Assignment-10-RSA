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
Assignment RSA Problem 3
"""


from sys import flags
from typing import List


SYMBOLS = "AEIOGNLTSR"


def int_cube_root(n: int) -> int:

    low = 0
    high = n

    # using binary search to find the integer cube root of n
    while low <= high:
        mid = (low + high) // 2
        cubed = mid * mid * mid

        if cubed == n:

            return mid
        elif cubed < n:
            low = mid + 1
        else:
            high = mid - 1

    return high
        

def NSizeHack(blocks: List[int], n: int) -> str:
    """
    Hack RSA knowing block size is 6, e is 3, and that none of the words end in the letter A 
    """

    base = len(SYMBOLS)
    block_size = 6
    plaintext = ""

    for block in blocks:

        block_int = int_cube_root(block)    

        for i in range(block_size):

            char_index = block_int % base
            block_int //= base  
            plaintext += SYMBOLS[char_index]

    return plaintext.rstrip(SYMBOLS[0]) 

def test():
    "Run tests"
    n = 14118956157108293655346808051133433894091646039538312006923399735362493605263203702497585893776717003286326229134304078204210728995962809448233282087726441833718356477474042405336332872075207334696535304102256981804931805888502587515310873257966538377740407422137907772437613376342940374815839154897315760145075243071401233858428232725214391295151698044147558454184807105787419519119343953276836694146614061330872356766933442169358208953710231872729486994792595105820069351163066330362191163434473421951082966346860965671789280887020440983279967498480147232734401682910892741619433374703999689201536556462802829353073
    blocks = [140932729664]
    assert NSizeHack(blocks, n) == "GAIN"
    blocks = [2744000]
    assert NSizeHack(blocks, n) == "AGE"
    blocks = [80286111144000, 2744]
    assert NSizeHack(blocks, n) == "AGEOGAGE"
    # TODO: test thoroughly by writing your own regression tests
    # This function is ignored in our marking

    # tests under this comment were written by Google Gemini

    # Repeat a full block. Its final A must stay when another block follows.
    blocks = [80286111144000, 80286111144000, 2744]
    assert NSizeHack(blocks, n) == "AGEOGAAGEOGAGE"

    # Use a different short final block. Preserve the A at the block boundary.
    blocks = [80286111144000, 140932729664]
    assert NSizeHack(blocks, n) == "AGEOGAGAIN"

    # Check the integer cube-root helper on and around an exact cube.
    assert int_cube_root(0) == 0
    assert int_cube_root(26) == 2
    assert int_cube_root(27) == 3
    assert int_cube_root(28) == 3

    print("All Part 3 tests passed.")


if __name__ == '__main__' and not flags.interactive:
    test()
