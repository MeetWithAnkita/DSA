'''
Count zeros in a number
'''
n = 1020304050
def count_zeros(n):
    if n == 0 :
        return 1
    if n < 10:
        return 0 
    if n % 10 == 0 :
        return 1 + count_zeros(n // 10)
    else:
        return count_zeros(n // 10)

print(count_zeros(n))
print(count_zeros(0))           
print(count_zeros(12345))     

'''
Complexity: O(log₁₀ n) time 
O(log₁₀ n) auxiliary space.
'''