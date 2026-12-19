# =====================================================================
# Rosalind LGIS: Longest Increasing Subsequence
# =====================================================================
#
# THE PROBLEM
#   Given a shuffled list of the numbers 1..n, find the longest run of numbers that keep going UP
#   (left to right, skipping is allowed), and the longest that keep going DOWN.
#   Rosalind sample (file: first line n = 5, second line the numbers):
#       5 1 4 2 3 -> increasing 1 2 3, decreasing 5 4 2 (5 4 3 also works)
#   "Permutation" here DESCRIBES the input (1..n shuffled) - it's not telling me to make permutations,
#   so no itertools. Ask: is the problem asking me to MAKE something, or describing what it hands me?
#
# ---------------------------------------------------------------------
# THE BIG IDEA: DYNAMIC PROGRAMMING (DP)
# ---------------------------------------------------------------------
#   Fill in a table where each answer reuses answers already saved
#   (same "reuse, don't restart" trick as KMP).
#   The question for each position i:
#       "What's the longest increasing run that ENDS exactly at nums[i]?"
#   Answer: look back at every earlier j with a SMALLER number. Whichever of those has the
#   longest run, I can extend it by 1. If nothing earlier is smaller, my run is just me (1).
#       length[i] = 1 + max(length[j] for earlier j with nums[j] < nums[i])
#   Also save WHICH j won (came_from) so we can rebuild the actual numbers at the end.
#
#   My paper table for 5 1 4 2 3:
#       position     0  1  2  3  4    (Python counts from 0)
#       number      5  1  4  2  3
#       length       1  1  2  2  3    <- longest increasing run ENDING at this number
#       came from    -  -  1  1  2    <- which earlier NUMBER it built on (follow these back to rebuild)
#       came_from   -1 -1  1  1  3    <- what the CODE stores: the earlier POSITION
#
#   How each column was filled:
#       5 (pos 0): nothing before it                    -> length 1
#       1 (pos 1): 5 is bigger, can't build on it       -> length 1
#       4 (pos 2): can build on 1 (length 1)            -> length 2, came_from 1
#       2 (pos 3): can build on 1 (length 1)            -> length 2, came_from 1
#       3 (pos 4): build on 1 (->2) or on 2 (->3); 2 wins -> length 3, came_from 3
#
#   Rebuild: the biggest length is 3, at position 4. Follow came_from backwards:
#       pos 4 (number 3) -> pos 3 (number 2) -> pos 1 (number 1) -> -1 (stop)
#       collected 3 2 1, reverse it -> 1 2 3
#
# WHEN TO USE THIS AGAIN
#   DP fits any "best X ending here, built from best answers to smaller pieces" problem:
#   edit distance, longest common subsequence, sequence alignment, counting paths.
#   Recipe: (1) decide what each table cell means, (2) fill it from cells already done,
#   (3) keep a came_from / "pointer" table if you need the actual answer, not just its size.
# =====================================================================


# ---------------------------------------------------------------------
# STEP 1: READ THE NUMBERS
# The file looks like:
#     5            <- n (how many numbers)
#     5 1 4 2 3    <- the permutation
# ---------------------------------------------------------------------
with open("rosalind_lgis.txt") as f:
    s = f.read().split()[1:]   # split() = break on spaces AND newlines; [1:] drops n (the first number)

nums = [int(x) for x in s]     # text -> numbers (the IEV line)
                               # a "list comprehension": build a list in one line
                               # (like sapply(s, as.integer) in R, or a for loop that .add()s in Java)


# ===== INCREASING =====
# ---------------------------------------------------------------------
# STEP 2: FILL THE DP TABLE (two columns: length and came_from)
# ---------------------------------------------------------------------
n = len(nums)
length = [1] * n          # "best length" column: every number alone is a run of 1 (like KMP's P = [0] * n)
came_from = [-1] * n      # "came from" column: -1 means "nothing"
                          # (0 is a real position, so 0 can't mean nothing)
                          # stores POSITIONS, not numbers, so we can follow the arrows back later

for i in range(n):                 # each number, left to right
    for j in range(i):             # every number BEFORE it ("look back"); for i=0, range(0) is empty
        # is that earlier number SMALLER, and would building on it beat my best so far?
        if nums[j] < nums[i] and length[j] + 1 > length[i]:
            length[i] = length[j] + 1     # new best length ending here
            came_from[i] = j              # remember the arrow back

# ---------------------------------------------------------------------
# STEP 3: REBUILD - start where the longest run ends, follow the arrows back
# ---------------------------------------------------------------------
end = length.index(max(length))   # max = the biggest length; .index = WHERE it is (we need the position)
                                  # (like which.max(length) in R; if there's a tie, the first one wins)
result = []
while end != -1:                  # while, not for: we don't know how many steps back there are
    result.append(nums[end])      # write down the NUMBER at this position
    end = came_from[end]          # jump to the position it came from

result.reverse()   # we walked backwards, so flip it - ONCE, after the loop
                   # (bug I hit: reverse() inside the while flipped every step -> 1 3 2)
                   # .reverse() changes the list IN PLACE and returns None (don't write x = x.reverse())
print(*result)


# ===== DECREASING =====
# ---------------------------------------------------------------------
# STEP 4: SAME THING FOR DECREASING
# Exactly the same, with ONE symbol changed: look back for BIGGER numbers (>) instead of smaller (<)
# (A function with the comparison as a parameter could avoid the copy - fine to leave as is.)
# ---------------------------------------------------------------------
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
#   (n * n / 2 checks: 9000 * 9000 / 2 = ~40 million. This is the O(n^2) DP; a faster
#    O(n log n) version exists, but this one is the one to learn first.)


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   .split()[1:]             split on whitespace, drop the first item
#   [int(x) for x in s]      list comprehension: convert every item
#   [1] * n / [-1] * n       a list of n ones / n minus-ones
#   for j in range(i):       look back at every position before i
#   cond1 and cond2          both must be True
#   max(list)                the biggest value
#   list.index(v)            the position of the first item equal to v
#   while end != -1:         follow came_from arrows until there are none left
#   list.reverse()           flip a list in place (returns None)
#   print(*result)           print list items with spaces
# ---------------------------------------------------------------------
