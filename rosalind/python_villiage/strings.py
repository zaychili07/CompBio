# =====================================================================
# Rosalind INI3: Strings and Lists (Python Village)
# =====================================================================
#
# THE PROBLEM
#   You get a long string and four numbers a, b, c, d.
#   Print the slice from a to b, then the slice from c to d (BOTH ends included).
#   Rosalind sample:
#       "HumptyDumptysatonawallHumptyDumptyhadagreatfallAlltheKingshorses..."  22 27 97 102
#       -> Humpty
#       -> Dumpty
#
# THE BIG IDEA
#   Use Python slicing: s[start:stop]. The catch: the stop index is NOT included,
#   so to include position b you write s[a:b+1].
#
# WHEN TO USE THIS AGAIN
#   Any time you need to cut a piece out of a sequence by position
#   (e.g. pull out a gene, a motif, or a k-mer from a DNA string).
# =====================================================================

# Strings at 10 16 163 172   (older dataset numbers; the code below uses 19 25 135 142)

# Note: "str" is also the name of Python's built-in string type (str(5) -> "5").
# Naming a variable "str" hides that built-in for the rest of the file. It works here,
# but a safer habit is a name like s or text.
str = "wbCwuDV568yphOp5DjrMarmota4upzHrPth38fXkBM9YG6NnVVV9nV5uRpxrGPX0IygFy4yKGmH8UMIWW3vDWOaqZSgSDJ0ELVpHitypXBcZYsraMLBfuoN8aYzd0YpX10CDDuhjacksoniKoAwjFcX2ymyyOoaszWl7ccRCcPeqZ7oRMCNY35sa4F2NC."
a = 19
b = 25
c = 135
d = 142
# s[a:b] gives positions a up to b-1 (stop is excluded, like Java's substring(a, b)).
# +1 makes the end inclusive, which is what Rosalind asks for.
# Positions count from 0 here (R would count from 1 and include both ends: substr(s, a, b)).
print(str[a:b+1])
print(str[c:d+1])


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   s[a:b]      slice: characters from index a up to (NOT including) b
#   s[a:b+1]    slice that includes index b too
#   str         built-in name for the string type - avoid using it as a variable name
# ---------------------------------------------------------------------
