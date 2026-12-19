# =====================================================================
# Rosalind HAMM: Counting Point Mutations (Hamming distance)
# =====================================================================
#
# THE PROBLEM
#   You get two DNA strings of the same length. Count the positions where they DIFFER.
#   That count is called the Hamming distance.
#   Rosalind sample:
#       GAGCCTACTAACGGGAT
#       CATCGTAATGACGGCCT
#       ^ ^ ^  ^ ^    ^^      <- 7 positions differ  -> answer 7
#
# THE BIG IDEA
#   Walk down both strings side by side, one position at a time.
#   Every time the two letters don't match, add 1 to a counter.
#
# WHEN TO USE THIS AGAIN
#   Any time you compare two sequences position by position: counting mutations,
#   approximate motif matching ("at most d mismatches"), transition/transversion ratios.
#   zip() is the go-to tool whenever you need to walk two lists/strings together.
# =====================================================================


# ---------------------------------------------------------------------
# STEP 1: READ THE FILE
# The file looks like:
#     GAGCCTACTAACGGGAT    <- string s
#     CATCGTAATGACGGCCT    <- string t
# ---------------------------------------------------------------------
with open ("rosalind_hamm.txt") as f:
    a = f.read().split()   # split on whitespace -> a list of the two lines: [s, t]

s = a[0]   # first DNA string (Python counts from 0, so [0] is the first item)
t = a[1]   # second DNA string


# ---------------------------------------------------------------------
# STEP 2: COMPARE THE TWO STRINGS POSITION BY POSITION
# ---------------------------------------------------------------------
mismatch = 0   # the counter has to start at 0 BEFORE the loop, so each mismatch adds onto it
# zip(s, t) pairs up the letters by position: (s[0], t[0]), (s[1], t[1]), ...
# "zip" as in a zipper joining two sides together - not a .zip file.
# for x, y in ... unpacks each pair into two variables at once.
# Java equivalent: for (int i = 0; i < s.length(); i++) { char x = s.charAt(i); char y = t.charAt(i); }
for x, y in zip(s, t):
    if x != y:
        mismatch += 1  # add one for every position where the letters differ

print(mismatch)   # the Hamming distance: how many positions DIFFER (not how many match)


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   f.read().split()     read the file and split on any whitespace into a list
#   a[0], a[1]           first and second items of a list (counting from 0)
#   zip(s, t)            walk two sequences side by side, in pairs
#   for x, y in ...:     unpack each pair into two variables
#   x != y               "not equal"
#   count += 1           add one to a counter
# ---------------------------------------------------------------------
