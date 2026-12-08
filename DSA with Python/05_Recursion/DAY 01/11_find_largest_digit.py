'''
Given an integer, find its largest digit using recursion.
'''
n = 58329

def find_largest_digit(n):
    if n == 0 :
        return 0
    return max((n % 10), find_largest_digit(n // 10))

print(find_largest_digit(n))

'''
Complexity
- Time: O(log₁₀ n)
- Auxiliary Space: O(log₁₀ n)
'''