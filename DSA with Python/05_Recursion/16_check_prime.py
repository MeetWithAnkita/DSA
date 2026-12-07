'''
Given an integer n, determine whether it is a prime 
number using recursion.
'''
 
def check_prime(n, divisor = 2):
    if n <= 1 :
        return False
    if divisor * divisor > n :
        return True
    if n % divisor == 0:
        return False    
    return check_prime(n, divisor + 1)
print(check_prime(7))   # True
print(check_prime(10))  # False
print(check_prime(1))   # False
print(check_prime(2))   # True
'''
Complexity
- Time: O(√n)
- Auxiliary space: O(√n) — recursive call stack.
'''
