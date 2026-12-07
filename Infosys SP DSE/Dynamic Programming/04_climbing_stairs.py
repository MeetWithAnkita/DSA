'''
Problem statement
You are climbing a staircase with n steps.

You can climb either:
- 1 step at a time.
- 2 steps at a time.
Find the total number of distinct ways to reach the top.
'''
n = 6
def climbing_ways(n):
    # climbing in two way 1 or 2 
    dp = {}
    def solve(n):
        if n == 0:
            return 1 
        if n < 0:
            return 0 
        if n in dp:
            return dp[n]
        dp[n] = solve(n - 1) + solve(n-2)
        return dp[n]
    return solve(n)

print(climbing_ways(n))