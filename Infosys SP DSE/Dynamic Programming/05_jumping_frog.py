'''
Problem statement
A frog is standing on the first stone. There are n stones, 
and each stone has a different height.

The frog wants to reach the last stone.

The frog can:
- Jump from the current stone to the next stone (1 step).
- Jump from the current stone to the stone after next (2 
steps).
The energy used for each jump is:

Energy = |height[i] - height[j]|


Your task is to find the minimum energy required for the 
frog to reach the last stone.
'''

heights = [10, 20, 30, 10]
# heights = [10, 30, 20]

def min_energy(h):
    n = len(h)
    dp = {}

    def solve(i):
        if i == 0 :
            return 0 
        if i in dp:
            return dp[i]
        one_jump = solve(i - 1) + abs(h[i] - h[i - 1])

        two_jump = float('inf')
        if i >= 2:
            two_jump = solve(i - 2) + abs(h[i] - h[i - 2])

        dp[i] = min(one_jump, two_jump)
        return dp[i]
    return solve(n-1)

print(min_energy(heights))