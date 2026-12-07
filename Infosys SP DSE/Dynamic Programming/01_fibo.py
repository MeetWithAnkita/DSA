
# Method 1: Memoization (Top-Down DP)
f = 5 
def fibo(f):
    dp = {}
    def solve(f):
        if f <= 1:
            return f
        if f in dp:
            return dp[f]
        dp[f] = solve(f-1) + solve(f-2)

        return dp[f]
    return solve(f)


print(fibo(f))

# 0 1 1 2 3