# =====================================================================
# Rosalind INI4: Conditions and Loops (Python Village)
# =====================================================================
#
# THE PROBLEM
#   Given two numbers a < b, add up all the ODD numbers from a to b (both included).
#   Rosalind sample:  a = 100, b = 200  ->  101 + 103 + ... + 199 = 7500
#
# THE BIG IDEA
#   Loop over every number from a to b. If it's odd, add it to a running total.
#   A number is odd when dividing by 2 leaves a remainder of 1.
#
# WHEN TO USE THIS AGAIN
#   The "running total" pattern (start at 0, add inside a loop) is everywhere:
#   counting bases, counting mismatches, summing probabilities.
# =====================================================================

# exercis 4: 4352 8452 conditions and logic
total = 0       # running total starts at 0, before the loop
print(total)    # QUIRK: this prints 0 before the real answer. Only the LAST printed number
                # is the answer to submit (this line was probably left over from testing).

a = 4352
b = 8452
c = 10000       # not used anywhere below - harmless leftover


# ---------------------------------------------------------------------
# LOOP OVER a..b AND ADD THE ODD NUMBERS
# ---------------------------------------------------------------------
# range(a, b + 1) gives a, a+1, ..., b. The stop is NOT included, so +1 is needed to reach b.
# Java equivalent: for (int i = a; i <= b; i++)      R equivalent: for (i in a:b)
for i in range(a,b + 1):
    if i % 2 == 1:      # % = remainder. Remainder 1 when divided by 2 -> odd
        total += i      # same as total = total + i (Python has += but NO ++ like Java)
print(total)


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   range(a, b + 1)   the numbers a through b (stop is excluded, hence + 1)
#   if cond:          an if statement; the indented block is the body (no { } like Java)
#   x % 2 == 1        remainder after dividing by 2 is 1 -> x is odd
#   total += i        add to a running total (Python has no i++)
# ---------------------------------------------------------------------
