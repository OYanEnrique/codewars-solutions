'''
Exclamation marks series #17: Put the exclamation marks and question marks on the balance - are they balanced?:

Each exclamation mark's weight is 2; each question mark's weight is 3. Putting two strings left and right on the balance - are they balanced?

If the left side is more heavy, return "Left"; if the right side is more heavy, return "Right"; if they are balanced, return "Balance".

Examples
"!!", "??"     -->  "Right"
"!??", "?!!"   -->  "Left"
"!?!!", "?!?"  -->  "Left"
"!!???!????", "??!!?!!!!!!!"  -->  "Balance"
'''
def balance(left, right):
    sum_left = sum([2 if c == '!' else 3 for c in left])
    sum_right = sum([2 if c == '!' else 3 for c in right])
    return "Right" if sum_right > sum_left else "Left" if sum_right < sum_left else "Balance"