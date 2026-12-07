'''
Given an integer n, count how many digits it contains 
using recursion.
'''
n = 12345 
def count_digit(n):
    if n == 0:
        return 0
    return (1 + count_digit(n // 10))

print(count_digit(n))
'''
Complexity	Value
Time	O(log₁₀ n)
Auxiliary Space	O(log₁₀ n)
'''