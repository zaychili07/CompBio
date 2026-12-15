# Rosalind PROB: Introduction to Random Strings
# For each GC-content x, how likely is a random DNA string (with that GC-content) to equal our DNA exactly?
#   P(G) = P(C) = x / 2        (the GC share split between two letters)
#   P(A) = P(T) = (1 - x) / 2  (the rest, split between two letters)
# Whole string = multiply every letter's probability. That gets TINY, so Rosalind wants log10.
# Log trick: log10(a * b * c) = log10(a) + log10(b) + log10(c)  -> a running SUM instead of a product

import math   # gives math.log10

# --- Step 1: read the file (two different kinds of lines) ---
with open ("rosalind_prob.txt") as f:
    s = f.read().split("\n")   # split by LINES first: ['ACGATACAA', '0.129 0.287 ...']

dna = s[0]            # line 1 = the DNA (letters, so NO float)
a_1 =s[1].split()     # line 2 split again by spaces -> ['0.129', '0.287', ...] (still text)


# --- Step 2: turn the text pieces into decimal numbers ---
numbers = []                       # [] = list   {} = dictionary   "" = string
for piece in a_1:                  # don't name a variable "range" (it overwrites Python's range)
    numbers.append(float(piece))   # float() for decimals (int() can't do 0.129)

# --- Step 3: for each x, add up the log10 of every letter's probability ---
results = []

for x in numbers:                  # outer loop: each GC-content
    total = 0                      # adding, so start at 0 (PPER multiplied, so it started at 1)
    for letter in dna:             # inner loop: straight over the letters
        if letter in "CG":         # is the LETTER inside "CG" ("CG" in letter is backwards; "G" or "C" is always True)
            total = total + math.log10(x / 2)          # total on BOTH sides = running sum
        else:                      # else lines up EXACTLY with its if
            total = total + math.log10((1 - x) / 2)    # A or T
    # once per x, after all the letters (lined up with "for letter")
    results.append(round(total, 3))   # round(value, 3) = 3 decimals

# --- Step 4: print once, at the end ---
print(*results)   # * -> numbers with spaces, no brackets
