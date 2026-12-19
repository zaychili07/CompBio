# =====================================================================
# Rosalind LEXV: Ordering Strings of Varying Length Lexicographically
# =====================================================================
#
# THE PROBLEM
#   The file gives an "alphabet" (some letters in a CUSTOM order) and a number m.
#   List every word you can make from that alphabet with length 1 up to m,
#   sorted like a dictionary - but using the file's letter order, not A-Z.
#
#   Rosalind sample:   D N A      (so D comes first, then N, then A)
#                      3
#   Output starts:     D, DD, DDD, DDN, DDA, DN, DND, DNN, DNA, DA, ...
#   Notice: a shorter word comes BEFORE any longer word that starts with it (D before DD).
#
# ---------------------------------------------------------------------
# THE BIG IDEA: BUILD EVERYTHING, THEN SORT WITH A CUSTOM KEY
# ---------------------------------------------------------------------
#   1. Build all words of length 1, 2, ..., m with itertools.product
#      (product = every combination WITH repeats allowed, like nested for-loops).
#   2. Sort them. The trick: turn each word into a list of positions in the alphabet,
#      e.g. with alphabet D N A:  "DNA" -> [0, 1, 2],  "AD" -> [2, 0].
#      Python compares lists item by item, and a shorter list that matches the start of
#      a longer one comes first ([0] < [0, 0]) - exactly the dictionary order we want.
#
# WHEN TO USE THIS AGAIN
#   - "List every string of length k from these letters" -> itertools.product(..., repeat=k)
#   - "Sort by some rule that isn't the normal order" -> sorted(..., key=a_function)
#     (like a Comparator in Java, but you only say WHAT to compare, not HOW)
# =====================================================================

from itertools import *   # brings in every tool from itertools (we only need product here)


# ---------------------------------------------------------------------
# STEP 1: READ THE ALPHABET AND THE MAX LENGTH
# The file looks like:
#     D N A
#     3
# ---------------------------------------------------------------------
# NOTE: this path starts with "/" -> it looks at the ROOT of the drive (e.g. C:/rosalind_lexv.txt),
# not the folder this script is in. If the file isn't found, that leading slash is why.
with open ("/rosalind_lexv.txt") as f:
    s = f.read().split("\n")   # split into lines: ["D N A", "3", ...]

l = []               # will hold every word we build
n = s[0].split()     # first line -> the alphabet as a list: ["D", "N", "A"] (order matters!)
m = int(s[1])        # second line -> the max word length, as a number


# ---------------------------------------------------------------------
# STEP 2: BUILD EVERY WORD OF LENGTH 1 .. m
# ---------------------------------------------------------------------
for k in range (1, m + 1):              # k = 1, 2, ..., m  (the + 1 because range stops BEFORE m + 1)
    for p in product(n, repeat = k):    # every k-letter combo, e.g. ("D", "N") - a tuple of letters
        l.append("".join(p))            # glue the tuple into one string: ("D", "N") -> "DN"


# ---------------------------------------------------------------------
# STEP 3: SORT USING THE FILE'S LETTER ORDER
# ---------------------------------------------------------------------
# positions("DNA") -> [0, 1, 2]: where each letter sits in the alphabet list
# n.index(letter) = position of letter in n (like list.indexOf in Java)
# BUG IN THE CODE BELOW: there is a stray "3" right after the "]" on the return line.
# That is a syntax error, so this file will NOT run until that "3" is deleted.
def positions(word):
    return [n.index(letter) for letter in word]3

# key = positions -> sort the words by their position-lists instead of by the words themselves
# (pass the function's NAME, no ( ) - sorted() calls it for you on each word)
l = sorted(l, key = positions)


# ---------------------------------------------------------------------
# STEP 4: WRITE THE ANSWER TO A FILE (one word per line - too long to copy from the screen)
# ---------------------------------------------------------------------
with open ("rosalind_lexv_answers.txt", "w") as out:   # "w" = open for WRITING (creates/overwrites)
    for word in l:
        out.write(word + "\n" )                        # write() does NOT add a newline, so add "\n"


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   from itertools import *       import everything from a module (fine for small scripts)
#   split("\n")                   split text into lines
#   product(letters, repeat=k)    every k-long combo, repeats allowed (like k nested loops)
#   "".join(p)                    glue a list/tuple of strings into one string
#   lst.index(x)                  position of x in a list
#   [f(x) for x in seq]           list comprehension: a short for-loop that builds a list
#   def name(arg): return ...     define a function
#   sorted(lst, key=func)         sort by func(item) instead of the item itself
#   open(path, "w") / out.write   write text to a file
# ---------------------------------------------------------------------
