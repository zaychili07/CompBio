'''
Given: Positive integers n≤100
 and m≤20.

Return: The total number of pairs of rabbits that will remain after the n-th month if all rabbits live for m months.
'''
# =====================================================================
# Rosalind FIBD: Mortal Fibonacci Rabbits
# =====================================================================
#
# THE PROBLEM
#   Same as the Fibonacci rabbits (FIB), but now rabbits DIE after m months.
#   Start with 1 newborn pair. A pair breeds from age 1 month onward (1 new pair each month).
#   How many pairs are alive after month n?
#   Rosalind sample:  n = 6, m = 3  ->  4
#
# THE BIG IDEA: TRACK HOW MANY PAIRS ARE AT EACH AGE
#   Keep a list "ages" with m slots:
#       ages[0] = newborn pairs, ages[1] = 1 month old, ..., ages[m-1] = oldest (about to die)
#   Each month:
#       newborns = everyone age 1 or older (they all breed)
#       everyone shifts one slot older; whoever was in the last slot falls off (dies)
#   Worked example, m = 3:
#       month 1: [1, 0, 0]  total 1
#       month 2: [0, 1, 0]  total 1
#       month 3: [1, 0, 1]  total 2
#       month 4: [1, 1, 0]  total 2   <- the original pair died
#       month 5: [1, 1, 1]  total 3
#       month 6: [2, 1, 1]  total 4   <- answer
#
# WHEN TO USE THIS AGAIN
#   Any population that changes by AGE or STAGE (age-structured models): keep a count per
#   age group and shift the list each time step. Also: when a simple formula gets messy,
#   simulating step by step with a small list is often easier.
# =====================================================================

# Inputs are typed in directly (no file to read)
n = 83   # number of months
m = 19   # how many months each rabbit lives


# ---------------------------------------------------------------------
# STEP 1: MONTH 1 - ONE NEWBORN PAIR, EVERY OTHER AGE SLOT EMPTY
# ---------------------------------------------------------------------
# [0] * (m - 1) makes a list of m-1 zeros (R: rep(0, m - 1)); + glues lists together.
ages = [1] + [0] * (m - 1)  # month 1 is done: 1 newborn pair


# ---------------------------------------------------------------------
# STEP 2: STEP FORWARD ONE MONTH AT A TIME
# ---------------------------------------------------------------------
for month in range(2, n + 1): # months 2..n (month 1 is already set up above)
    # ages[1:] = every slot EXCEPT the newborns - newborns are too young to breed yet.
    # sum() adds up a list (same as sum() in R).
    newborns = sum(ages[1:])
    # shift everyone one month older:
    #   ages[:-1] = every slot except the LAST one (those rabbits die of old age)
    #   [newborns] + ... puts the new babies at the front, in slot 0
    ages = [newborns] + ages[:-1]

print(sum(ages)) # total pairs alive = add up every age group


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   ''' ... '''          a multi-line string at the top, used here as a note (a "docstring")
#   [0] * k              a list of k zeros
#   list1 + list2        glue two lists together
#   lst[1:]              everything except the first item
#   lst[:-1]             everything except the last item (negative index counts from the end)
#   sum(lst)             add up all numbers in a list
#   range(2, n + 1)      the numbers 2 through n
# ---------------------------------------------------------------------
