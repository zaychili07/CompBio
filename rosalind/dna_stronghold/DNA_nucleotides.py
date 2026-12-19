# =====================================================================
# Rosalind DNA: Counting DNA Nucleotides   (exercise 1)
# =====================================================================
#
# THE PROBLEM
#   The file has one DNA string. Count how many A, C, G and T it has,
#   and print the four counts in that order, separated by spaces.
#
#   Rosalind sample:
#       AGCTTTTCATTCTGACTGCAACGGGCAATATGTCTCTGTGTGGATTAAAAAAAGAGTGTCTGATAGCAGC
#       -> 20 12 17 21
#
# ---------------------------------------------------------------------
# THE BIG IDEA: A DICTIONARY OF COUNTERS
# ---------------------------------------------------------------------
#   A dictionary maps a KEY to a VALUE (like a HashMap in Java, or a named list in R).
#   Walk through the string one letter at a time:
#       seen this letter before?  -> add 1 to its count
#       first time?               -> start its count at 1
#   At the end, count["A"] is the number of A's, and so on.
#
# WHEN TO USE THIS AGAIN
#   Any "how many of each thing" problem (letters, codons, k-mers, names...) -> dictionary counter.
#   (Shortcut for later: s.count("A") counts one letter directly, as in GC content.)
#
# This file solves it TWICE: the first version, then a second try with comments.
# Both do the same thing. Only the SECOND one prints, so the answer shows up once.
# =====================================================================


# ---------------------------------------------------------------------
# FIRST TRY
# The file looks like:
#     AGCTTTTCATTCTGACTGCAACGG...   (one long line)
# ---------------------------------------------------------------------
with open ("rosalind_dna.txt") as f:
  s =  f.read().strip()   # .strip() removes the newline at the end (otherwise "\n" gets counted too)
count = {}                # {} = an EMPTY DICTIONARY (letter -> how many)
for base in s:            # looping over a string gives one letter at a time
    if base in count:     # "in" on a dictionary checks the KEYS (like containsKey in Java)
        count[base] += 1  # seen before -> add 1 (+= 1 is count = count + 1; Python has no ++)
    else:
        count[base] = 1   # first time -> create the key with a count of 1

# print several things -> spaces between them. The comma before ")" is harmless (ignored).
# (Turned off with # so the answer isn't printed twice - the second try prints it.)
# print(count["A"],count["C"],count["G"],count["T"],)


# ---------------------------------------------------------------------
# SECOND TRY (exercise 1) - same logic again, with notes
# ---------------------------------------------------------------------
with open ("rosalind_dna.txt") as f:
    s = f.read().strip() # read the file, drop the trailing newline
count = {}
for base in s:
    if base in count:
        count[base] += 1 # already in the dictionary -> add 1 to that letter's count
    else:
        count[base] = 1  # not in it yet -> this is the first one, so its count starts at 1
print(count["A"],count["C"],count["G"],count["T"],)



# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   .strip()            remove spaces/newlines from both ends of a string
#   {}                  an empty dictionary (key -> value), like a Java HashMap
#   for ch in string:   loop over each letter
#   key in d            does the dictionary have this key?
#   d[key] += 1         add 1 to the value stored under key
#   d[key] = 1          create (or overwrite) a key
#   print(a, b, c)      prints the values with a space between each
# ---------------------------------------------------------------------
