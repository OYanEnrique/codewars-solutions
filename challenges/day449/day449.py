'''
Max-min arrays:

Description:
In this Kata, you will be given an array of unique elements, and your task is to rearrange the values so that the first max value is followed by the first minimum, followed by second max value then second min value, etc.

For example:

solve([15,11,10,7,12]) = [15,7,12,10,11]
The first max is 15 and the first min is 7. The second max is 12 and the second min is 10 and so on.

More examples in the test cases.

Good luck!
'''

def solve(arr):
    f_list = []
    while len(arr) > 0:
        max_n = max(arr)
        min_n = min(arr)
        if len(arr) == 1:
            f_list.append(max_n)
            return f_list
        try:
            f_list.append(max_n)
            arr.remove(max_n)
        except:
            pass
        try:
            f_list.append(min_n)
            arr.remove(min_n)
        except:
            pass
    return f_list