'''
Problem: Given an integer n, reverse its digits using 
recursion.'''

n = 1234
def reverse(n):
    if n == 0 :
        return ""
    return str(n % 10) + reverse(n // 10)

print(int(reverse(n)))

'''
Complexity	Value
Time	O(d)
Auxiliary space	O(d)
'''
