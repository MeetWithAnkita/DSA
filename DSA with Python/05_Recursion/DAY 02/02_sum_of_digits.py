'''
Given an integer, calculate the sum of its digits using recursion.
'''
n = 58329
def total_digit(n):
    if n == 0 :
        return 0 
    return (n % 10) + total_digit(n // 10)

print(total_digit(n))

'''
Complexity
- Time: O(log₁₀ n)
- Auxiliary Space: O(log₁₀ n)
'''