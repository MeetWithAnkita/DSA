'''
Practice 16: Find the power of a number using recursion
'''

base = 2
exponent = 5

def power_no(base, exponent):
    if exponent == 0 :
        return 1 
    return base * power_no(base, exponent - 1)

print(power_no(base, exponent))
'''
Complexity
- Time: O(exponent)
- Auxiliary space: O(exponent)
'''