'''
Print numbers from 1 to N using recursion
'''
n = 5 
def print_to_n(n):
    if n == 0 :
        return 
    print_to_n(n - 1)
    print(n)

print_to_n(n)

'''
Complexity:
- Time: O(n)
- Auxiliary space: O(n)
'''
