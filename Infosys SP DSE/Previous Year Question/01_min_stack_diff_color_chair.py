'''
Stacking Chairs by Colour
Easy

You are given N chairs in an array chair, where chair[i] 
is the colour of the i-th chair. Arrange the chairs into 
stacks so that a stack holds chairs of only one colour, 
except that chairs of colour 0 may be stacked on top of 
chairs of any other colour. Each stack can hold at most H 
chairs, and a stack made only of colour 0 chairs is also 
allowed.

Return the minimum number of stacks required to arrange 
all the chairs.

Example 1:

Input: chair = [1, 1, 2, 0, 0], H = 2
Output: 3
Explanation: The two chairs of colour 1 fill one stack. 
The chair of colour 2 takes a second stack with 1 spare 
place, so one colour 0 chair goes on top of it. The last 
colour 0 chair needs a third stack.

Example 2:

Input: chair = [1, 2, 3], H = 5
Output: 3
Explanation: Chairs of different non-zero colours can 
share a stack, so each colour needs its own stack even 
though there is plenty of room.

Example 3:

Input: chair = [1, 1, 1, 0, 0, 2, 2, 0], H = 3
Output: 3
Explanation: The three chairs of colour 1 fill one stack. The two chairs of colour 2 take a second stack with 1 spare place, which holds one colour 0 chair. The remaining two colour 0 chairs go into a third stack.

Constraints:

1 <= N <= 10^5, where N = chair.length
0 <= chair[i] <= 10^9
1 <= H <= 10^9
'''

# chair = [1, 1, 2, 2, 1, 1, 0, 0]
# H = 2
chair = [1, 1, 1, 2, 0, 3]
H = 2 

def min_stacks(c, H):
    # count frequency of each color
    count = {}
    for color in c:
        count[color] = count.get(color, 0) + 1 

    # calculate stacks for non-zero colors
    total_stacks = 0 
    empty_places = 0 
    for color in count:
        if color != 0:
            chairs = count[color]
            stacks = (chairs + H - 1) // H
            total_stacks += stacks
            empty_places += (stacks * H) - chairs

    # Handle color 0 chairs
    zero_chairs = count.get(0, 0)
    remaining = max(0, zero_chairs - empty_places)

    # create additional stacks if needed
    total_stacks += (remaining + H - 1) // H

    return total_stacks

print(min_stacks(chair, H))
