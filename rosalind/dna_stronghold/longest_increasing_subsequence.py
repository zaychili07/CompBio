# Rosalind LGIS: Longest Increasing Subsequence
# Given a shuffled list of the numbers 1..n, find the longest run of numbers that keep going UP
#   (left to right, skipping is allowed), and the longest that keep going DOWN.
# Sample: 5 1 4 2 3 -> increasing 1 2 3, decreasing 5 4 2 (5 4 3 also works)
# "Permutation" here DESCRIBES the input (1..n shuffled) - it's not telling me to make permutations,
#   so no itertools. Ask: is the problem asking me to MAKE something, or describing what it hands me?
#
# New idea: DYNAMIC PROGRAMMING - fill in a table where each answer reuses answers already saved
#   (same "reuse, don't restart" trick as KMP).
# My paper table for 5 1 4 2 3:
#   number      5  1  4  2  3
#   length      1  1  2  2  3    <- longest increasing run ENDING at this number
#   came from   -  -  1  1  2    <- which earlier number it built on (follow these back to rebuild)

# --- Step 1: read the numbers ---
with open("rosalind_lgis.txt") as f:
    s = f.read().split()[1:]   # split() = break on spaces AND newlines; [1:] drops n (the first number)

nums = [int(x) for x in s]     # text -> numbers (the IEV line)


# ===== INCREASING =====
n = len(nums)
length = [1] * n          # "best length" column: every number alone is a run of 1 (like KMP's P = [0] * n)
came_from = [-1] * n      # "came from" column: -1 means "nothing" (0 is a real position, so it can't mean nothing)
                          # stores POSITIONS, not numbers, so we can follow the arrows back later

for i in range(n):                 # each number, left to right
    for j in range(i):             # every number BEFORE it ("look back")
        # is that earlier number SMALLER, and would building on it beat my best so far?
        if nums[j] < nums[i] and length[j] + 1 > length[i]:
            length[i] = length[j] + 1     # new best length ending here
            came_from[i] = j              # remember the arrow back

# --- rebuild: start where the longest run ends, follow the arrows back ---
end = length.index(max(length))   # max = the biggest length; .index = WHERE it is (we need the position)
result = []
while end != -1:                  # while, not for: we don't know how many steps back there are
    result.append(nums[end])      # write down the NUMBER at this position
    end = came_from[end]          # jump to the position it came from

result.reverse()   # we walked backwards, so flip it - ONCE, after the loop
                   # (bug I hit: reverse() inside the while flipped every step -> 1 3 2)
print(*result)


# ===== DECREASING =====
# Exactly the same, with ONE symbol changed: look back for BIGGER numbers (>) instead of smaller (<)
n = len(nums)
length = [1] * n
came_from = [-1] * n

for i in range(n):
    for j in range(i):
        if nums[j] > nums[i] and length[j] + 1 > length[i]:   # > instead of <
            length[i] = length[j] + 1
            came_from[i] = j

end = length.index(max(length))
result = []
while end != -1:
    result.append(nums[end])
    end = came_from[end]

result.reverse()
print(*result)

# Note: ~9000 numbers -> the double loop does ~40 million checks, so it takes about 30 seconds.
