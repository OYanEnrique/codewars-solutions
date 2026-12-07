from itertools import zip_longest
'''
Dictionary from two lists:

Description:
There are two lists, possibly of different lengths. The first one consists of keys, the second one consists of values.

Write a function that returns a dictionary created from keys and values. If there are not enough values, the rest of keys should have an empty value (for example None / null / nil depending on your programming language). If there not enough keys, just ignore the rest of values.

Examples
Example 1:

keys = ["a", "b", "c", "d"]
values = [1, 2, 3]
# returns {"a": 1, "b": 2, "c": 3, "d": None}
Example 2:

keys = ["a", "b", "c"]
values = [1, 2, 3, 4]
# returns {"a": 1, "b": 2, "c": 3}
'''
def create_dict(keys, values):
    return {a:b for a, b in zip_longest(keys,values)} if len(keys) > len(values) else {a:b for a, b in zip(keys,values)}