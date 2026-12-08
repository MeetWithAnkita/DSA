'''
Write a recursive Python function to calculate the sum of 
numbers from 1 to N.
'''
n = 5
total = 0
def recursion_sum(n):
    if n == 0:
        return 0
    return n + recursion_sum(n - 1)

print(recursion_sum(n))