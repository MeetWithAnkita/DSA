'''
Problem: Given an integer n, calculate the product of all its digits using recursion.
'''
n = 234
def product_digits(n):
    if n == 0 :
        return 1 
    return (n % 10) * product_digits(n // 10)

print(product_digits(n))

'''
Complexity	Value
Time	O(log₁₀ n)
Auxiliary Space	O(log₁₀ n)
'''