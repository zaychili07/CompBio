# Rosalind IEV: Calculating Expected Offspring
# The file has 6 numbers: how many couples there are of each genotype pairing:
#   1: AA x AA   2: AA x Aa   3: AA x aa   4: Aa x Aa   5: Aa x aa   6: aa x aa
# Every couple has exactly 2 children.
# Question: how many children do we EXPECT to show the dominant trait (at least one A)?
# Expected = couples x 2 children x chance each child is dominant, added up over all 6 types.
# Sample: 1 0 0 1 0 1 -> 3.5   (1x2x1 + 1x2x0.75 + 1x2x0 = 2 + 1.5 + 0)

# --- Step 1: read the 6 numbers ---
with open("rosalind_iev.txt") as f:
    s = f.read().split()          # split() with nothing inside splits on any spaces -> list of 6 strings

# They come in as TEXT ('18676' - see the quotes), so turn each one into a number
# [int(x) for x in s] = "a new list of int(x) for each x in s" (a short for-loop + append)
# The right side must use a name that already exists (s); the left side makes the new name (nums)
nums = [int(x) for x in s]


# --- Step 2: the chance a child is dominant, for each couple type (Punnett squares) ---
# AA x anything -> every child gets an A           -> 1
# Aa x Aa       -> 3 of the 4 boxes have an A      -> 0.75
# Aa x aa       -> 2 of the 4 boxes have an A      -> 0.5
# aa x aa       -> no A anywhere                   -> 0
# Careful: 0.5 with a DOT - "0,5" is two items (0 and 5)
chances = [1, 1, 1, 0.75, 0.5, 0]


# --- Step 3: running total ---
total = 0
for i in range(6):                                # i = 0..5, one per couple type
    # same position [i] in both lists = the same couple type, so they line up
    total = total + nums[i] * 2 * chances[i]      # couples x 2 children x chance

print(total)
