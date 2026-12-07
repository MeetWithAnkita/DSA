'''
Choosing Two Advertising Slots
Medium || +20 pts
A broadcast lasts N minutes; minute i is worth a[i] to an advertiser, and some minutes are worth less than nothing because the audience switches off. Two advertising slots must be bought, each a run of consecutive minutes of length at least L.
The regulator insists the slots be separated: at least 6 minutes must lie between the end of the first slot and the start of the second.
Return the largest total worth of two such slots, or 1 if two slots cannot fit.
Example 1:
Input: a = [2, - 1, 3, - 4, 5, 1] L = 2 G = 1
Output: 10
Explanation: The first slot is minutes 0 to 2 (worth 2-1+ 3 = 4), minute 3 (worth -4) lies between the slots, and the second slot is minutes 4 to 5 (worth 5 +16). The total is 10.
'''
'''
Rules:
- Each slot must contain at least L elements.
- At least G elements must remain between the two slots.
- We need to maximize their combined sum.
- If two slots cannot fit, return -1.
'''
a = [2, -1, 3, -4, 5, 1]
L = 2
G = 1


def max_two_slots(a, L, G):
    n = len(a)
    if 2 * L + G > n:
        return -1

    # Prefix sum
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + a[i]

    # Best first slot
    best_first = [float('-inf')] * n

    min_prefix = float('inf')
    best = float('-inf')

    for end in range(n):

        if end >= L - 1:

            start = prefix[end - L + 1]

            min_prefix = min(min_prefix, start)

            current = prefix[end + 1] - min_prefix

            best = max(best, current)

        best_first[end] = best

    # Suffix maximum
    suffix = [0] * (n + 1)

    suffix[n] = prefix[n]

    for i in range(n - 1, -1, -1):
        suffix[i] = max(prefix[i], suffix[i + 1])

    # Combine two slots
    answer = float('-inf')

    for s in range(L, n - L + 1):

        first_limit = s - G - 1

        if first_limit < 0:
            continue

        first = best_first[first_limit]

        second = suffix[s + L] - prefix[s]

        answer = max(answer, first + second)

    return answer

print(max_two_slots(a, L, G))

'''
Complexity:
- Time: O(N)
- Space: O(N)
'''