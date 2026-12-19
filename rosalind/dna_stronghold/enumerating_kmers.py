# =====================================================================
# Rosalind LEXF: Enumerating k-mers Lexicographically
# =====================================================================
#
# THE PROBLEM
#   You get an alphabet (some letters, already in order) and a number n.
#   List EVERY string of length n you can build from that alphabet, in dictionary order.
#   Rosalind sample:
#       A C G T
#       2
#   -> AA AC AG AT CA CC CG CT GA GC GG GT TA TC TG TT   (one per line, 4^2 = 16 total)
#
# THE BIG IDEA
#   This is the "cartesian product" of the alphabet with itself n times - like nested
#   for-loops, one loop per position. itertools.product does all of that for us,
#   and it already comes out in the right order (because the alphabet is given in order).
#
# WHEN TO USE THIS AGAIN
#   Any "list every possible combination WITH repeats" problem: all k-mers,
#   all possible codons (product("ACGT", repeat=3)), all sign patterns (+/-).
#   (Order matters and no repeats -> itertools.permutations instead.)
# =====================================================================

from itertools import product   # like a Java import: pulls in the product tool from Python's library


# ---------------------------------------------------------------------
# STEP 1: READ THE FILE
# The file looks like:
#     A C G T      <- line 0: the alphabet, letters separated by spaces
#     2            <- line 1: n, the length of each string
# ---------------------------------------------------------------------
with open("rosalind_lexf.txt") as f:   # open the input file
    lines = f.read().split("\n")       # read it all, then cut it into lines at each newline

alphabet = lines[0].split()   # line 0 is the alphabet -> list like ["A", "C", "G", "T"]
n = int(lines[1])             # line 1 is the number n. int() turns the text "2" into the number 2


# ---------------------------------------------------------------------
# STEP 2: BUILD EVERY STRING AND WRITE THEM TO A FILE
# The answer is long, so it goes into a file instead of the screen.
# ---------------------------------------------------------------------
with open("rosalind_lexf_answers.txt", "w") as out:   # "w" = open for WRITING (makes/overwrites it)
    # product(alphabet, repeat = n) hands back every combo as a tuple, e.g. ("A", "C")
    for p in product(alphabet, repeat = n):
        # "".join(p) glues the tuple's letters together with nothing between -> "AC"
        # write() does NOT add a newline by itself (unlike print), so add "\n"
        out.write("".join(p) + "\n")


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   from itertools import product   import one tool from a library module
#   text.split("\n")                cut text into lines
#   int("2")                        turn text into a whole number
#   product(items, repeat=n)        every length-n combination, repeats allowed, in order
#   "".join(letters)                glue a list/tuple of strings into one string
#   open(name, "w")                 open a file for writing
#   out.write(text)                 write text to a file (add your own "\n")
# ---------------------------------------------------------------------
