'''
Problem: Given a string, reverse it using recursion.
'''
s = "python"
def reverse_string(s, index, rev = ""):
    if index < 0:
        return rev
    rev = rev + s[index]
    return reverse_string(s, index - 1, rev)
    

print(reverse_string(s, len(s)-1))

'''
Complexity analysis
For your particular implementation:
- Time Complexity: O(n²) in the worst case because Python strings are immutable and repeated concatenation copies characters.
- Auxiliary Space Complexity: O(n²) including accumulated strings and the recursive call stack.
An optimized implementation using a list accumulator and "".join() can achieve O(n) time and O(n) space.
'''