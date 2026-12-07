no = 5 
# def fibo(no):
#     dp = {}
#     def solve(no):
#         if no <= 1:
#             return no 
#         if no in dp:
#             return dp[no]
#         dp[no] = solve(no - 1) + solve(no - 2)
#         return dp[no]
#     return solve(no)

def fibo(no):
    dp = [0] * (no + 1)
    dp[0] = 0 
    dp[1] = 1 
    for i in range(2, no+1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[no]

print(fibo(no))

'''
Approach	Time	Space
Memoization	O(n)	O(n)
Tabulation	O(n)	O(n)
'''