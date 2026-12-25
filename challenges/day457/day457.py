'''
Evens and Odds:

This kata is about converting numbers to their binary or hexadecimal representation:

If a number is even, convert it to binary.
If a number is odd, convert it to hex.
Numbers will be positive. The hexadecimal string should be lowercased.
'''
def evens_and_odds(n):
    return str(bin(n))[2:] if n % 2 == 0 else str(hex(n))[2:]