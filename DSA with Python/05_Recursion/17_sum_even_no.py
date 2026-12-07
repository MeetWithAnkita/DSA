'''
Find the sum of even numbers from 1 to N using recursion
'''
n = 10 
def sum_even_nos(n):
    if n <= 1:
        return 0 
    if n % 2 == 0 :
        return n + sum_even_nos(n - 1)
    else:
        return sum_even_nos(n - 1)

print(sum_even_nos(n))
'''
Complexity
- Time: O(n)
- Auxiliary space: O(n)
'''