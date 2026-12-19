# =====================================================================
# Rosalind IPRB: Mendel's First Law
# =====================================================================
#
# THE PROBLEM
#   A population has k organisms that are AA (homozygous dominant),
#   m that are Aa (heterozygous), and n that are aa (homozygous recessive).
#   Pick 2 DIFFERENT organisms at random and mate them.
#   What is the chance their child shows the DOMINANT trait (has at least one A)?
#
#   Rosalind sample: 2 2 2   ->   0.78333
#
# ---------------------------------------------------------------------
# THE BIG IDEA: COUNT THE OPPOSITE, THEN DO 1 - THAT
# ---------------------------------------------------------------------
#   "At least one A" has many cases. "Child is aa" has only 3, so compute that instead:
#       aa x aa  -> child is aa  100% of the time
#       Aa x Aa  -> child is aa  1/4 of the time    (Punnett square: 1 box of 4)
#       Aa x aa  -> child is aa  1/2 of the time    (2 boxes of 4)
#   Any pair with an AA in it can never give aa, so those pairs add 0.
#   The chance of PICKING a pair: first pick X/t, second pick (X-1)/(t-1) if it's the same
#   type (one is already gone), or Y/(t-1) if it's a different type.
#   Aa x aa can happen in two orders (Aa first OR aa first), hence the * 2.
#   Answer = 1 - (sum of the three "aa child" chances).
#
#   Worked sample (k=m=n=2, t=6):
#       aa x aa: 2/6 * 1/5 * 1       = 0.0667
#       Aa x Aa: 2/6 * 1/5 * 1/4     = 0.0167
#       Aa x aa: 2/6 * 2/5 * 2 * 1/2 = 0.1333
#       1 - 0.2167 = 0.78333
#
# WHEN TO USE THIS AGAIN
#   Any probability question with "at least one" -> it's usually easier to compute
#   the chance of NONE and subtract from 1.
#   Drawing two WITHOUT putting the first back -> second draw is out of (t - 1).
# =====================================================================

from itertools import *   # NOT actually used in this file - leftover import, harmless


# ---------------------------------------------------------------------
# STEP 1: READ THE THREE COUNTS
# The file looks like:
#     2 2 2          <- k (AA)  m (Aa)  n (aa)
# ---------------------------------------------------------------------
with open ("rosalind_iprb.txt") as f:   # open the file (auto-closes after the block)
    s = f.read().split()                # -> ["2", "2", "2"]  (still TEXT)

# one variable per number, turned from text into int
k = int(s[0])   # AA count
m = int(s[1])   # Aa count
n = int(s[2])   # aa count

t = k + m + n   # total population - the bottom of every first-pick fraction


# ---------------------------------------------------------------------
# STEP 2: THE PROBABILITY FUNCTION
# def = define a function (like a Java method). It takes k, m, n and returns one number.
# Note: it uses t from OUTSIDE the function (a "global" variable). That works here because
# t was set above, but passing t in (or computing it inside) would be cleaner.
# Also: / in Python 3 always gives a decimal (2/6 = 0.333...), unlike int / int in Java.
# ---------------------------------------------------------------------
def probability(k, m, n):
       t_1 = n/t * (n - 1)/(t - 1) * 1            # aa x aa  -> aa child 100%
       t_2 = m/t * (m - 1)/ (t - 1) * (1/4)       # Aa x Aa  -> aa child 1/4
       t_3 = m/t * n/(t - 1) * 2 * 1/2            # Aa x aa (either order, so * 2) -> aa child 1/2
       return (1 - (t_1 + t_2 + t_3))             # everything else has at least one A

print(probability(k, m, n))



# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   f.read().split()     whole file -> list of strings split on whitespace
#   int(x)               text -> whole number
#   def name(a, b): ...  define a function; return sends back the result
#   a / b                true division: always a decimal result (use // for whole-number division)
#   global variable      a function can READ a variable defined outside it (t here)
# ---------------------------------------------------------------------
