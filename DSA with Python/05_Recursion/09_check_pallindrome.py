def check_pallindrome(n):
    def reverse(n):
        if n == 0 :
            return ""
        return str(n % 10) + reverse(n // 10)
        
    return str(n) == reverse(n)

print(check_pallindrome(121))

'''
Let d be the number of digits.
- Time: O(d)
- Auxiliary space: O(d)
'''