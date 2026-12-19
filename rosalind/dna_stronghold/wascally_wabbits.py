'''
Given: Positive integers n≤40
 and k≤5

Return: The total number of rabbit pairs that will be present after n
 months, if we begin with 1 pair and in each generation, every pair of reproduction-age rabbits produces a litter of k
 rabbit pairs (instead of only 1 pair).
'''
# =====================================================================
# Rosalind FIB: Rabbits and Recurrence Relations
# =====================================================================
#
# THE PROBLEM
#   Start with 1 pair of baby rabbits. Babies take 1 month to grow up.
#   Every month, each grown-up pair has k new baby pairs. Rabbits never die.
#   How many pairs after n months?
#   Rosalind sample:  n = 5, k = 3  ->  19
#
# THE BIG IDEA: A RECURRENCE (each month built from the two before it)
#   pairs this month = pairs last month             (everyone survives)
#                    + k * pairs two months ago     (those are old enough to breed now)
#       F(n) = F(n-1) + k * F(n-2)
#   Worked example, k = 3:
#       month: 1  2  3  4   5
#       pairs: 1  1  4  7  19
#   We only ever need the LAST TWO months, so keep just two variables and slide them forward.
#
# WHEN TO USE THIS AGAIN
#   Any "the next value depends on the previous one or two" problem (recurrence /
#   dynamic programming). Mortal rabbits (FIBD) is the follow-up when rabbits can die.
# =====================================================================

# Inputs are typed in directly (no file to read)
n = 34   # number of months
k = 2    # baby pairs per grown-up pair each month

# Python can set two variables in one line: prev gets 1, curr gets 1
prev, curr = 1, 1 # months 1 and 2: one pair each (the first pair is still growing up in month 2)


# ---------------------------------------------------------------------
# SLIDE FORWARD ONE MONTH AT A TIME
# ---------------------------------------------------------------------
for month in range(3, n + 1): # months 3..n (months 1 and 2 are already set above)
    # Both right-hand values are computed FIRST, then assigned together. So:
    #   new prev = old curr
    #   new curr = old curr + k * old prev       <- F(n) = F(n-1) + k * F(n-2)
    # In Java you'd need a temp variable: int temp = curr; curr = curr + k*prev; prev = temp;
    prev, curr = curr, curr + k * prev
print(curr)   # total number of pairs after month n


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   ''' ... '''              a multi-line string at the top, used here as a note (a "docstring")
#   a, b = 1, 1              set two variables at once
#   a, b = b, a + b          update both at once (no temp variable needed)
#   range(3, n + 1)          the numbers 3 through n
# ---------------------------------------------------------------------
