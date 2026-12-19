# =====================================================================
# Rosalind PROB: Introduction to Random Strings
# =====================================================================
#
# THE PROBLEM
#   You get one DNA string and a list of GC-contents (decimals like 0.129).
#   For EACH GC-content x: imagine a random DNA string built with that GC-content.
#   How likely is it to come out EXACTLY equal to our DNA? Report log10 of that chance.
#
#   Rosalind sample:
#       ACGATACAA
#       0.129 0.287 0.423 0.476 0.641 0.742 0.783
#   answer:
#       -5.737 -5.217 -5.263 -5.360 -5.958 -6.628 -7.009
#
# ---------------------------------------------------------------------
# THE BIG IDEA: MULTIPLY LETTER CHANCES, BUT ADD THEIR LOGS
# ---------------------------------------------------------------------
#   Chance of each letter, given GC-content x:
#       P(G) = P(C) = x / 2          (the GC share split between two letters)
#       P(A) = P(T) = (1 - x) / 2    (the rest, split between two letters)
#   Whole string = multiply every letter's chance. That gets TINY (it can round to 0.0),
#   so Rosalind asks for log10 instead.
#   Log trick: log10(a * b * c) = log10(a) + log10(b) + log10(c)
#       -> keep a running SUM of logs instead of a running product.
#
#   Tiny example, DNA "GA" with x = 0.5:
#       P(G) = 0.25, P(A) = 0.25 -> product 0.0625 -> log10 = -1.204
#       log10(0.25) + log10(0.25) = -0.602 + -0.602 = -1.204   (same answer)
#
# WHEN TO USE THIS AGAIN
#   Any "probability of a whole sequence" where each position is independent:
#   multiply per-position chances, or (safer) add their logs. Also the start of
#   likelihood scoring in later problems (e.g. comparing models, HMMs).
# =====================================================================

import math   # gives math.log10 (like Java's Math.log10, or log10() in R)


# ---------------------------------------------------------------------
# STEP 1: READ THE FILE (two different kinds of lines)
# The file looks like:
#     ACGATACAA                                  <- line 1: the DNA
#     0.129 0.287 0.423 0.476 0.641 0.742 0.783  <- line 2: the GC-contents
# ---------------------------------------------------------------------
with open ("rosalind_prob.txt") as f:
    s = f.read().split("\n")   # split by LINES first: ['ACGATACAA', '0.129 0.287 ...']

dna = s[0]            # line 1 = the DNA (letters, so NO float)
a_1 =s[1].split()     # line 2 split again by spaces -> ['0.129', '0.287', ...] (still text)


# ---------------------------------------------------------------------
# STEP 2: TURN THE TEXT PIECES INTO DECIMAL NUMBERS
# Text "0.129" and the number 0.129 are different things (like String vs double in Java).
# ---------------------------------------------------------------------
numbers = []                       # [] = list   {} = dictionary   "" = string
for piece in a_1:                  # don't name a variable "range" (it overwrites Python's range)
    numbers.append(float(piece))   # float() for decimals (int() can't do 0.129); like Double.parseDouble


# ---------------------------------------------------------------------
# STEP 3: FOR EACH x, ADD UP THE log10 OF EVERY LETTER'S CHANCE
# Two loops: outer = each GC-content, inner = each letter of the DNA.
# ---------------------------------------------------------------------
results = []

for x in numbers:                  # outer loop: each GC-content
    total = 0                      # adding, so start at 0 (PPER multiplied, so it started at 1)
    for letter in dna:             # inner loop: straight over the letters (no index needed)
        # "letter in 'CG'" asks: is this letter one of the characters in "CG"?
        # Lessons: "CG" in letter is BACKWARDS; and  letter == "G" or "C"  is ALWAYS True,
        # because a non-empty string like "C" counts as True on its own.
        if letter in "CG":
            total = total + math.log10(x / 2)          # total on BOTH sides = running sum
        else:                      # else lines up EXACTLY with its if (indentation = Java's { })
            total = total + math.log10((1 - x) / 2)    # A or T
    # once per x, after all the letters (lined up with "for letter", so it's outside the inner loop)
    results.append(round(total, 3))   # round(value, 3) = 3 decimals (like round(x, 3) in R)


# ---------------------------------------------------------------------
# STEP 4: PRINT ONCE, AT THE END
# ---------------------------------------------------------------------
print(*results)   # * spreads the list out -> numbers with spaces, no brackets


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   import math          load a built-in module; then use math.log10(...)
#   with open(...) as f  open a file and auto-close it when the block ends
#   f.read()             the whole file as one string
#   .split("\n")         split text into lines
#   .split()             split on any whitespace (spaces, tabs, newlines)
#   float("0.129")       text -> decimal number
#   list.append(x)       add one item to the end of a list (like ArrayList.add)
#   for x in list:       loop straight over the items (like Java's for-each)
#   x in "CG"            is x one of the characters in this string?
#   math.log10(x)        log base 10
#   round(v, 3)          round to 3 decimals
#   print(*results)      print list items separated by spaces
# ---------------------------------------------------------------------
