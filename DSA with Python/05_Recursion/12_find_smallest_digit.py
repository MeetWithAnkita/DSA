n = 58329

def smallest_digit(n):
    if n == 0 :
        return float('inf') 
    return min(n % 10 , smallest_digit(n // 10))

print( smallest_digit(n))
'''
Complexity
- Time: O(log₁₀ n)
- Auxiliary Space: O(log₁₀ n)
'''