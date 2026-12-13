'''
Length and two values:

Given an integer n and two other values, build an array of size n filled with these two values alternating.

Examples
5, true, false     -->  [true, false, true, false, true]
10, "blue", "red"  -->  ["blue", "red", "blue", "red", "blue", "red", "blue", "red", "blue", "red"]
0, "one", "two"    -->  []
'''
def alternate(n, first_value, second_value):
    f_list = []
    while len(f_list) < n:
        if not n:
            return []
        else:
            f_list.append(first_value)
            if len(f_list) < n:
                f_list.append(second_value)
    return f_list
