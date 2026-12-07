'''
Practice 17: Check whether a number is a power of 2
Given an integer n, check whether it is a power of 2 using recursion.
'''

def check_power_2(n):
    if n <= 0 :
        return False
    if n == 1:
        return True
    if n % 2 == 0: 
        return check_power_2(n // 2)
    else:
        return False
print(check_power_2(16))
print(check_power_2(8))
print(check_power_2(10))
print(check_power_2(1))
print(check_power_2(0))

'''
Complexity
- Time: O(log₂ n)
- Auxiliary space: O(log₂ n)
'''