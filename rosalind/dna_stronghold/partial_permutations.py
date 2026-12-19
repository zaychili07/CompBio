# =====================================================================
# Rosalind PPER: Partial Permutations
# =====================================================================
#
# THE PROBLEM
#   The file has two numbers, n and k.
#   How many ways can you pick k items out of n when the ORDER matters?
#   (Picking A then B counts as different from picking B then A.)
#   Give the answer mod 1,000,000 (the remainder after dividing by 1,000,000).
#
#   Rosalind sample: 21 7
#       21 * 20 * 19 * 18 * 17 * 16 * 15 = 586,051,200   ->   mod 1,000,000 = 51200
#
# ---------------------------------------------------------------------
# THE BIG IDEA: A RUNNING PRODUCT, COUNTING DOWN
# ---------------------------------------------------------------------
#   1st pick: n choices. 2nd pick: n-1 left. 3rd pick: n-2 left ... k picks in total.
#   So the answer = n * (n-1) * (n-2) * ... with exactly k numbers multiplied together.
#   We only need the COUNT, not the actual list of arrangements,
#   so there is no need for itertools.permutations (like in PERM) - just multiply.
#   Taking % 1,000,000 after every multiply keeps the number small the whole way.
#
# WHEN TO USE THIS AGAIN
#   Any "how many ways / arrangements" problem where only the NUMBER is asked for,
#   especially with "give the answer modulo X" -> running product (or sum) with % each step.
#   If the problem asks you to LIST the arrangements, use itertools instead (see PERM).
# =====================================================================


# ---------------------------------------------------------------------
# STEP 1: READ THE TWO NUMBERS
# The file looks like:
#     21 7
# ---------------------------------------------------------------------
with open ("rosalind_pper.txt") as f: # open the file; "with" closes it for you when the block ends
    pperm = f.read().split()          # read all the text, split on spaces -> ["21", "7"] (still TEXT)

t_1 = int(pperm[0])  # n: int() turns the text "21" into the number 21 (like Integer.parseInt in Java)
t_2 = int(pperm[1])  # k: how many picks


# ---------------------------------------------------------------------
# STEP 2: MULTIPLY n * (n-1) * ... (k numbers), keeping only the last 6 digits
# ---------------------------------------------------------------------
total = 1  # start at 1 -> multiplying by 1 changes nothing (starting at 0 would wipe everything out)

# range(START, STOP, STEP): start at n, count DOWN by 1 (step -1), stop at n - k
# range stops BEFORE the stop value, so this gives exactly k numbers: 21, 20, ..., 15 (NOT 14)
# Java equivalent:  for (int i = t_1; i > t_1 - t_2; i--)
for i in range(t_1, t_1 - t_2, -1):
    # i is the number that changes each pass -> multiply by i, not by t_1
    # total on BOTH sides = running product (same pattern as MRNA)
    # % 1_000_000 keeps the number small (the _ is just a digit separator, like 1,000,000)
    total = total * i % 1_000_000
print(total)


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   with open(...) as f:     open a file and auto-close it when the block ends
#   f.read().split()         whole file as text, split on any whitespace -> list of strings
#   int(x)                   text -> whole number
#   range(a, b, -1)          count DOWN from a, stopping BEFORE b
#   x % m                    remainder after dividing by m ("mod")
#   1_000_000                underscores in numbers are ignored; they just make it readable
# ---------------------------------------------------------------------
