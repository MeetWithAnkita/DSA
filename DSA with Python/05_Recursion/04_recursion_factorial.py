'''
Calculate factorial using recursion.
'''

n = 5 
def recursio_factorial(n):
    if n == 0 :
        return 1
    return n * recursio_factorial(n - 1)

print(recursio_factorial(n))
'''
Complexity	Value	Reason
Time	    O(n)	n recursive calls
Space	    O(n)	Recursive call stack
'''
