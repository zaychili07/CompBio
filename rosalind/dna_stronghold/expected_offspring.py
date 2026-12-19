# =====================================================================
# Rosalind IEV: Calculating Expected Offspring
# =====================================================================
#
# THE PROBLEM
#   The file has 6 numbers: how many couples there are of each genotype pairing:
#       1: AA x AA   2: AA x Aa   3: AA x aa   4: Aa x Aa   5: Aa x aa   6: aa x aa
#   Every couple has exactly 2 children.
#   Question: how many children do we EXPECT to show the dominant trait (at least one A)?
#
#   Rosalind sample: 1 0 0 1 0 1  ->  3.5
#       (1 x 2 x 1) + (1 x 2 x 0.75) + (1 x 2 x 0) = 2 + 1.5 + 0 = 3.5
#
# ---------------------------------------------------------------------
# THE BIG IDEA: EXPECTED VALUE = ADD UP (how many x chance)
# ---------------------------------------------------------------------
#   For each couple type: couples x 2 children x chance each child is dominant.
#   Add that up over all 6 types. Keep two lists that LINE UP by position:
#       nums[i]    = how many couples of type i
#       chances[i] = chance a child of type i is dominant
#
# WHEN TO USE THIS AGAIN
#   Any "how many do we EXPECT" question -> sum of (count x probability).
#   Any time two lists line up position-by-position -> loop over i and use list[i] in both.
# =====================================================================


# ---------------------------------------------------------------------
# STEP 1: READ THE 6 NUMBERS
# The file looks like:
#     1 0 0 1 0 1
# ---------------------------------------------------------------------
with open("rosalind_iev.txt") as f:
    s = f.read().split()          # split() with nothing inside splits on any spaces -> list of 6 strings

# They come in as TEXT ('18676' - see the quotes), so turn each one into a number
# [int(x) for x in s] = "a new list of int(x) for each x in s" (a short for-loop + append)
# (like sapply(s, as.integer) in R)
# The right side must use a name that already exists (s); the left side makes the new name (nums)
nums = [int(x) for x in s]


# ---------------------------------------------------------------------
# STEP 2: THE CHANCE A CHILD IS DOMINANT, FOR EACH COUPLE TYPE (Punnett squares)
# ---------------------------------------------------------------------
# AA x anything -> every child gets an A           -> 1
# Aa x Aa       -> 3 of the 4 boxes have an A      -> 0.75
# Aa x aa       -> 2 of the 4 boxes have an A      -> 0.5
# aa x aa       -> no A anywhere                   -> 0
# Careful: 0.5 with a DOT - "0,5" is two items (0 and 5). (Bug I hit.)
chances = [1, 1, 1, 0.75, 0.5, 0]


# ---------------------------------------------------------------------
# STEP 3: RUNNING TOTAL
# ---------------------------------------------------------------------
total = 0                                         # start at 0 for a SUM (start at 1 for a product)
for i in range(6):                                # i = 0..5, one per couple type
    # same position [i] in both lists = the same couple type, so they line up
    total = total + nums[i] * 2 * chances[i]      # couples x 2 children x chance

print(total)


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   f.read().split()        whole file -> list of strings split on whitespace
#   [int(x) for x in s]     list comprehension: turn every string into an int
#   [1, 0.75, 0.5]          a list can mix ints and decimals; decimals use a DOT, never a comma
#   range(6)                0, 1, 2, 3, 4, 5 (stops BEFORE 6)
#   lst[i]                  item at position i (counting from 0)
#   total = total + ...     running sum
# ---------------------------------------------------------------------
