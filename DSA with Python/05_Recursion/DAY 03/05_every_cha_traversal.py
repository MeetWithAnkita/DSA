'''
Problem: Print every character of a string using recursion.
'''
s = "PYTHON"
def traversal(s, index):
    if index == len(s):
        return 
    print(s[index])
    return traversal(s, index + 1)

print(traversal(s, 0))

'''
Complexity
- Time Complexity: O(n)
- Auxiliary Space Complexity: O(n)
'''
