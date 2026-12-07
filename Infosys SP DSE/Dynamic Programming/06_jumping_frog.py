heights = [10, 40, 20, 30]

def min_energy(h):
    n = len(h)
    dp = {}   
    def solve(i):
        if i == 0:
            return 0 
        if i in dp:
            return dp[i]
        one_jump = solve(i-1) + abs(h[i] - h[i-1])

        two_jump = float('inf')
        if i >= 2:
            two_jump = solve(i-2) + abs(h[i] - h[i-2])

        dp[i] = min(one_jump, two_jump)
        return dp[i]
    return solve(n-1)
   

print(min_energy(heights))