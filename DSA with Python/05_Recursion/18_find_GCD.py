'''
Practice 15: Find the GCD using Recursion
Problem: Given two integers, find their Greatest Common 
Divisor (GCD).

GCD(a,b) = GCD(b, a mod b)

Take two numbers: a and b.
Divide a by b and find the remainder.
Replace a with b.
Replace b with the remainder.
Repeat until the remainder becomes zero.
The remaining a is the GCD.
'''
# a = 24
# b = 36
a = 48
b = 18
def GCD(a,b):
    if b == 0 :
        return a
    return GCD(b, a % b)

print(GCD(a,b))

'''
Complexity
- Time: O(log(min(a, b)))
- Auxiliary space: O(log(min(a, b))) 
due to the recursive call stack.
'''


