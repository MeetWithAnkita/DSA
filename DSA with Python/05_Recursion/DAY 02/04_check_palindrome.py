n = 121 

def reverse_no(n, rev = 0):
    if n == 0 :
        return rev 
    rev = rev * 10 + (n % 10)
    return reverse_no(n // 10, rev )

def check_pallindrome(n):
    if n < 0 :
        return False 
    rev_no = reverse_no(n)
    return rev_no == n

print(check_pallindrome(n))     
print(check_pallindrome(123))   
print(check_pallindrome(1221))  
