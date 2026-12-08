'''
Implement palindrome checking using two-pointer recursion.
'''
s = "racecar"
def check_pallindrome(s, left, right):
    if left >= right:
        return True
    if s[left] == s[right]:
        return check_pallindrome(s, left + 1, right - 1)
    else:
        return False 

print(check_pallindrome(s, 0, len(s) - 1))
'''
Complexity analysis
- Time Complexity: O(n)
- Auxiliary Space Complexity: O(n) 
due to the recursive call stack.
'''