# =====================================================================
# Rosalind REVC: Complementing a Strand of DNA
# =====================================================================
#
# THE PROBLEM
#   Given a DNA string, return its REVERSE COMPLEMENT:
#     1. reverse it (read it backwards)
#     2. swap each base for its partner: A <-> T, C <-> G
#   Rosalind sample:  AAAACCCGGT  ->  ACCGGGTTTT
#       reversed:     TGGCCCAAAA
#       complemented: ACCGGGTTTT
#
# THE BIG IDEA
#   Reverse with the slice [::-1], then walk through each base and look up its
#   partner in a dictionary, gluing the partners into a new string.
#   (The order of the two steps doesn't matter - you get the same answer either way.)
#
# WHEN TO USE THIS AGAIN
#   Any time you need the OTHER strand of DNA: searching both strands for a motif,
#   finding reverse palindromes (restriction sites), or reading open reading frames.
#   The dictionary-lookup trick works for any "translate each letter" job (e.g. codons).
# =====================================================================

# ex3: this code makes the reverse complement of a strand of DNA (corrected version)


# ---------------------------------------------------------------------
# STEP 1: READ THE FILE
# The file is one line of DNA, e.g.:
#     AAAACCCGGT
# ---------------------------------------------------------------------
with open ("rosalind_revc.txt") as f:
    s = f.read().strip()    # .strip() removes the "\n" at the end - otherwise pair["\n"] would crash


# ---------------------------------------------------------------------
# STEP 2: REVERSE, THEN SWAP EACH BASE FOR ITS PARTNER
# ---------------------------------------------------------------------
pair = {"A" : "T", "T" : "A", "C" : "G", "G" : "C"}   # dictionary: base -> its partner
comp = ""                    # start with an empty string and add to it
rev = s[::-1]                # reverses the string ([start:stop:step] with step -1 = backwards)
for base in rev:             # looping over a string gives one character at a time
    comp += pair[base]       # look up the partner and stick it on the end

print (comp)


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   f.read().strip()     read the whole file, remove whitespace/newlines at the ends
#   {"A": "T", ...}      a dictionary used as a lookup table
#   s[::-1]              the string backwards
#   for ch in s:         loop over each character in a string
#   comp += x            glue x onto the end of a string
# ---------------------------------------------------------------------
