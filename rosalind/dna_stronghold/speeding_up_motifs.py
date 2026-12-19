# =====================================================================
# Rosalind KMP: Speeding Up Motif Finding (the KMP "failure array")
# =====================================================================
#
# THE PROBLEM
#   For EVERY position in the string, look at the text ENDING exactly there.
#   What's the longest piece of it that also matches the START of the string?
#   (not counting the whole string from the beginning - that would always "match itself")
#   That number is P[i]. Output P for every position.
#
#   Small example: AGCAGCA -> 0 0 0 1 2 3 4
#       position 6 (the last A): the text ending there is "...AGCA", and "AGCA" is also how
#       the string starts -> P[6] = 4
#   Rosalind sample:
#       CAGCATGGTATCACAGCAGAG -> 0 0 0 1 2 0 0 0 0 0 0 1 2 1 2 3 4 5 3 0 0
#
# ---------------------------------------------------------------------
# THE BIG IDEA: REUSE ANSWERS YOU ALREADY SAVED
# ---------------------------------------------------------------------
#   Strings can be 100,000 letters, so checking every piece at every position is too slow
#   (that's ~n*n work). KMP walks the string ONCE and keeps one number, `length`:
#       "the last `length` letters I read match the first `length` letters of s"
#   At each new letter s[i]:
#     - MATCH (s[i] == s[length]): the match grows by 1.
#     - MISMATCH: don't throw the match away. The best SHORTER match that still works
#       is already saved in P[length - 1]. Fall back to it and try again.
#       Keep falling back until it matches or length hits 0.
#   Then save P[i] = length.
#
#   Why the fallback works: if the last `length` letters match the start, then
#   P[length - 1] tells you the longest piece at the END of that match which ALSO
#   matches the start. That's the next-best candidate - no need to re-read anything.
#
#   Trace on paper, s = AABAAA   (positions 0 1 2 3 4 5)
#       i | s[i] | length before | what happens                                | length after | P[i]
#       --+------+---------------+---------------------------------------------+--------------+-----
#       0 |  A   |       -       | position 0 is always 0                      |      0       |  0
#       1 |  A   |       0       | s[1]=A == s[0]=A  -> match, grow            |      1       |  1
#       2 |  B   |       1       | s[2]=B != s[1]=A  -> fall back to P[0]=0    |              |
#         |      |       0       | s[2]=B != s[0]=A  -> no match, stays 0      |      0       |  0
#       3 |  A   |       0       | s[3]=A == s[0]=A  -> match, grow            |      1       |  1
#       4 |  A   |       1       | s[4]=A == s[1]=A  -> match, grow            |      2       |  2
#       5 |  A   |       2       | s[5]=A != s[2]=B  -> fall back to P[1]=1    |              |
#         |      |       1       | s[5]=A == s[1]=A  -> match, grow            |      2       |  2
#   Answer: 0 1 0 1 2 2
#   (Row 5 is the whole trick: "AAB" failed, but P[1] remembered "A" still matches, so we
#    only had to check one letter instead of starting over.)
#
# WHEN TO USE THIS AGAIN
#   Fast pattern search: "find every place motif M appears in a huge text" (SUBS on big input),
#   or anything asking "how much of the start repeats at the end?" (prefix = suffix questions).
#   The general lesson, "save answers in a list and reuse them", is also the core of
#   dynamic programming (see LGIS).
#
# PRACTICE AGAIN: trace a small string on paper (i, length, P each step), then rewrite from memory.
# =====================================================================


# ---------------------------------------------------------------------
# STEP 1: READ THE FASTA FILE
# The file looks like:
#     >Rosalind_87                     <- header line (the name)
#     CAGCATGGTATCACAGCAGAG            <- DNA, possibly wrapped over several lines
# Only ONE f.read() - a second read gets "" because the file is already at the end
# ---------------------------------------------------------------------
with open("rosalind_kmp.txt") as f:
    lines = f.read().strip().split("\n")   # read once, split into lines

s = "".join(lines[1:])   # line 0 is the header (>Rosalind_xxxx); glue the DNA lines together
                         # "".join(list) = glue with nothing in between (like paste(x, collapse="") in R)
n = len(s)


# ---------------------------------------------------------------------
# STEP 2: THE ALGORITHM (build P left to right)
# ---------------------------------------------------------------------
P = [0] * n     # one answer per position; position 0 is always 0
                # [0] * n = a list of n zeros (like new int[n] in Java, or rep(0, n) in R)
length = 0      # "the last `length` letters I read match the first `length` letters of s"
                # so s[length] = the NEXT letter of the start we hope to see

for i in range(1, n):    # start at 1: position 0 is already 0
    # MISMATCH: don't start over - fall back to the best shorter match we already saved
    # (e.g. matched "CAGCA", next letter fails -> P[4] = 2 says "CA" still matches, try from there)
    # `while`, not `if`: one fallback might not be enough, so keep falling back until it fits or hits 0
    # `length > 0` comes first so we never read P[-1] (in Python that's the LAST item, not an error!)
    while length > 0 and s[i] != s[length]:
        length = P[length - 1]

    # MATCH: the current letter extends the match by one
    if s[i] == s[length]:
        length = length + 1

    # save the answer for THIS position - must be INSIDE the loop (lined up with if/while)
    # (bug I hit: outside the loop it only saved the last position -> the output was all zeros)
    P[i] = length


# ---------------------------------------------------------------------
# STEP 3: WRITE THE ANSWER TO A FILE (too long to copy from the terminal)
# ---------------------------------------------------------------------
with open("rosalind_kmp_output.txt", "w") as out:   # "w" = open for WRITING (creates/overwrites)
    print(*P, file=out)    # * spreads the list out with spaces; file=out prints into the file
# Before uploading, open the file and check it isn't all zeros


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   f.read().strip().split("\n")   whole file -> trimmed -> list of lines
#   lines[1:]                      every line except the first (skip the FASTA header)
#   "".join(list)                  glue a list of strings into one string
#   [0] * n                        a list of n zeros
#   range(1, n)                    1, 2, ..., n-1
#   while cond1 and cond2:         loop while both are true; `and` stops early if cond1 is False
#   list[-1]                       the LAST item (negative indexes count from the end)
#   open(name, "w")                open a file for writing
#   print(*P, file=out)            print list items with spaces into a file instead of the screen
# ---------------------------------------------------------------------
