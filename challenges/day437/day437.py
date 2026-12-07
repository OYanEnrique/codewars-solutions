'''
Plus - minus - plus - plus - ... - Count:

Count how often sign changes in array.

result
number from 0 to ... . Empty array returns 0

example
const arr = [1, -3, -4, 0, 5];

/*
| elem | count |
|------|-------|
|  1   |  0    |
| -3   |  1    |
| -4   |  1    |
|  0   |  2    |
|  5   |  2    |
*/

catchSignChange(arr) == 2;
'''
def catch_sign_change(lst):
    if not lst:
        return 0
    str_lst = ['-' if str(i).startswith('-') else '+' for i in lst]
    previous = str_lst[0]
    counter = 0
    for i in str_lst:
        if i != previous:
            counter += 1
            previous = i
    return counter