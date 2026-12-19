# =====================================================================
# Rosalind RNA: Transcribing DNA into RNA
# =====================================================================
#
# THE PROBLEM
#   Given a DNA string, turn it into RNA by replacing every T with U.
#   Rosalind sample:  GATGGAACTTGACTACGTAAATT  ->  GAUGGAACUUGACUACGUAAAUU
#
# THE BIG IDEA
#   Build a new string one letter at a time: if the base is T, add U;
#   otherwise copy the base as-is.
#   (Shortcut you could also use: s.replace("T", "U") does the whole thing in one call.)
#
# WHEN TO USE THIS AGAIN
#   Any "go through a string and change some letters" job. This is the first step
#   before translating RNA into protein (PROT problem).
# =====================================================================

# Ex2: Transcribing DNA to RNA: replace "T" with "U"


# ---------------------------------------------------------------------
# STEP 1: READ THE FILE
# The file is one line of DNA, e.g.:
#     GATGGAACTTGACTACGTAAATT
# ---------------------------------------------------------------------
with open ("rosalind_rna.txt") as f:
    s = f.read().strip()   # .strip() drops the "\n" at the end of the file
rna = ""                   # empty string to build the answer into


# ---------------------------------------------------------------------
# STEP 2: COPY EACH BASE, SWAPPING T FOR U
# ---------------------------------------------------------------------
for base in s:              # one character at a time
    if base == "T":         # == compares strings by value in Python (in Java you'd need .equals)
        rna += "U"
    else:
        rna += base
print(rna)


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   f.read().strip()     read the file, trim the newline
#   for ch in s:         loop over each character
#   if / else:           choose between two actions (indentation marks each block)
#   ==                   compare two strings (works on the text itself, unlike Java's ==)
#   rna += "U"           glue onto the end of a string
#   s.replace("T","U")   (not used here) the one-line way to do the same thing
# ---------------------------------------------------------------------
