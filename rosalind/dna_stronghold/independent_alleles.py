# =====================================================================
# Rosalind LIA: Independent Alleles
# =====================================================================
#
# THE PROBLEM
#   Tom is AaBb (generation 0). Every organism mates with an AaBb partner
#   and has exactly 2 children. Given generation k and a number N:
#   what is the probability that AT LEAST N organisms in generation k are AaBb?
#
#   Sample:  "2 1"   ->   0.684
#
# MY PAPER WORK (this was the real problem - the code just writes it down)
#   1. Punnett square for one gene, crossing with Aa:
#          AA x Aa -> AA, Aa          -> Aa half the time
#          Aa x Aa -> AA, Aa, Aa, aa  -> Aa half the time
#          aa x Aa -> Aa, aa          -> Aa half the time
#      ALWAYS 50%, whatever the parent is! So every generation looks the same
#      and I never have to track who the parents were.
#   2. Two independent genes -> multiply: P(AaBb) = 1/2 x 1/2 = 1/4
#   3. Each organism has 2 children: gen 0 = 1, gen 1 = 2, gen 2 = 4 ... gen k = 2^k
#   4. Sample (k=2, N=1): 4 organisms.
#          P(none is AaBb) = (3/4)^4 = 81/256
#          P(at least 1)   = 1 - (3/4)^4 = 0.684   <- matches!
#
# ---------------------------------------------------------------------
# THE BIG IDEA: THE BINOMIAL FORMULA
# ---------------------------------------------------------------------
#   "1 - none" only works for "at least 1". For "at least N" in general,
#   add up the chance of EXACTLY i, for every i from N up to n:
#
#       P(exactly i) = C(n, i)  x  p^i  x  (1-p)^(n-i)
#                      |           |       |
#                      |           |       the other n-i organisms are NOT AaBb
#                      |           these i organisms ARE AaBb
#                      how many ways to pick WHICH i of the n they are
#                      ("n choose i" - like PPER, but order doesn't matter)
#
#   Example, n = 4, i = 1:  C(4,1) = 4 ways (1st, 2nd, 3rd or 4th organism)
#       P(exactly 1) = 4 x (1/4)^1 x (3/4)^3 = 0.422
#
# WHEN TO USE THIS AGAIN
#   Any "n independent tries, each with the same chance p - what's the chance
#   of at least / exactly / at most N successes?" -> binomial.
#   Coin flips, mutations at n sites, how many neurons fire, how many
#   offspring show a trait...
# =====================================================================

import math     # built-in maths module - gives us math.comb (n choose i)


# ---------------------------------------------------------------------
# STEP 1: READ k AND N
# The file looks like:
#     5 7          <- one line, two numbers separated by a space
# ---------------------------------------------------------------------
# NEW TRICK - CHAINING: read -> split -> convert, all in one line.
# Python works through it piece by piece:
#     f.read()                  -> "5 7\n"        (the whole file as text)
#     .split()                  -> ["5", "7"]     (split on spaces/newlines - nothing in the ( ) !)
#     [int(x) for x in ...]     -> [5, 7]         (each piece -> a number, same as IEV)
#     k, N = [5, 7]             -> k = 5, N = 7   (unpacking, same as SORT)
# The same thing on separate lines (what I already knew):
#     s = f.read()
#     parts = s.split()
#     nums = [int(x) for x in parts]
#     k, N = nums
# Tip: read a long chained line from the INSIDE OUT - what does each piece hand to the next?
with open("rosalind_lia.txt") as f:
    k, N = [int(x) for x in f.read().split()]   # "6 18" -> [6, 18] -> k = 6, N = 18

n = 2 ** k        # organisms in generation k: 2, 4, 8, ... (gen 2 = 4, like your paper)
                  # ** is "to the power of" in Python (^ means something else - don't use it)
p = 0.25          # chance ONE organism is AaBb: 1/2 (Aa) x 1/2 (Bb)


# ---------------------------------------------------------------------
# STEP 2: ADD UP "EXACTLY i" FOR EVERY i FROM N TO n
# ---------------------------------------------------------------------
total = 0                                                   # running total (IEV pattern), 0 for a sum
for i in range(N, n + 1):                                   # exactly N, N+1, ..., up to all n
                                                            # (+1 because range stops one BEFORE the end)
    total += math.comb(n, i) * p ** i * (1 - p) ** (n - i)  # P(exactly i are AaBb)
print(round(total, 3))                                      # Rosalind wants 3 decimal places


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   import math                    use the built-in maths module
#   math.comb(n, i)                "n choose i": ways to pick i things out of n (order doesn't matter)
#   a ** b                         a to the power b  (2 ** 3 = 8)
#   [int(x) for x in s.split()]    text like "5 7" -> list of numbers [5, 7]
#   a, b = [5, 7]                  unpack a list into two names
#   f.read().split()               chaining: each method works on the result of the one before
#   range(N, n + 1)                N up to AND including n
#   total += ...                   running total
#   round(x, 3)                    3 decimal places
# ---------------------------------------------------------------------
