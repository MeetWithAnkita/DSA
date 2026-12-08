n = 5 
def print_in_reverse(n):
    if n == 0 :
        return 
    print(n)
    print_in_reverse(n - 1)

print_in_reverse(n)
'''
Complexity:
- Time: O(n)
- Auxiliary space: O(n)
'''