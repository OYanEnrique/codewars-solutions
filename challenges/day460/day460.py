'''
Count consonants:

Complete the function that takes a string of English-language text and returns the number of consonants in the string.

Consonants are all letters used to write English excluding the vowels a, e, i, o, u.
'''
def consonant_count(s):
    s = s.lower()
    return sum([s.count(c) for c in set(s.lower()) if c not in ['a','e','i','o','u'] and c.isalpha()])