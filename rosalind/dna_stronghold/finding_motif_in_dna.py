# =====================================================================
# Rosalind SUBS: Finding a Motif in DNA
# =====================================================================
#
# THE PROBLEM
#   The file has two DNA strings: a long one s, and a short one t (the "motif").
#   Print every position where t appears inside s. Positions count from 1, not 0,
#   and matches are allowed to overlap.
#
#   Rosalind sample:
#       s = GATATATGCATATACTT
#       t = ATAT
#       -> 2 4 10
#   (ATAT starts at 2 AND at 4 - those two overlap, which is why we move 1 letter at a time)
#
# ---------------------------------------------------------------------
# THE BIG IDEA: A SLIDING WINDOW
# ---------------------------------------------------------------------
#   Put a "window" as wide as t at the start of s. Does the slice under it equal t?
#   Slide the window right by ONE letter and check again. Repeat until it hits the end.
#       GATATATGCATATACTT
#       GATA                  pos 1: no
#        ATAT                 pos 2: yes
#         TATA                pos 3: no
#          ATAT               pos 4: yes ...
#
# WHEN TO USE THIS AGAIN
#   Any "find every place where X appears" or "look at every chunk of length k" problem
#   (motifs, k-mers, codons with step 3 as in PROT) -> sliding window with s[i : i + k].
# =====================================================================


# ---------------------------------------------------------------------
# STEP 1: READ THE TWO STRINGS
# The file looks like:
#     GATATATGCATATACTT     <- s
#     ATAT                  <- t
# ---------------------------------------------------------------------
with open ("rosalind_subs.txt") as f:
    dna = f.read().split("\n")   # split into lines -> ["GATATATGCATATACTT", "ATAT", ...]

s = dna[0]   # the long DNA string
t = dna[1]   # the motif we're looking for


# ---------------------------------------------------------------------
# STEP 2: SLIDE THE WINDOW AND COLLECT THE MATCHES
# ---------------------------------------------------------------------
total = []   # a LIST [] to collect positions ({} would make a dictionary - wrong tool here)

# range(START, STOP, STEP):
#   START 0, STEP 1 = check every position
#     (step 2 would skip overlapping matches; step -1 counts DOWN and would run 0 times here)
#   STOP = len(s) - len(t) + 1 -> one past the last start where t still fits
#   e.g. 17 - 4 = 13 is the last start, and range stops BEFORE the stop, so stop = 14 (the + 1)
for i in range(0, len(s) - len(t) + 1, 1):
    # the window: len(t) letters starting at i (same sliding-window idea as PROT's s[i:i+3])
    # slices are [start : end] and the end is NOT included, so this is exactly len(t) letters
    if s[i : i + len(t)] == t:
        total.append(i + 1)   # + 1 because Python counts from 0 but Rosalind counts from 1
        # append uses ( ) because it's a function, and it goes on the LIST, not on t (a string)


# ---------------------------------------------------------------------
# STEP 3: PRINT ONCE, AFTER THE LOOP (not indented - otherwise it prints every pass)
# ---------------------------------------------------------------------
print(*total)   # * unpacks the list -> numbers with spaces, no brackets (the PERM trick)


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   split("\n")          split text into lines
#   len(x)               length of a string or list
#   range(a, b, step)    numbers from a up to (NOT including) b
#   s[i : j]             slice: letters i..j-1 (end not included)
#   ==                   compare two strings (Java needs .equals(); Python just uses ==)
#   lst.append(x)        add x to the end of a list
#   print(*lst)          print list items with spaces, no brackets
# ---------------------------------------------------------------------
