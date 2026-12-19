# =====================================================================
# Rosalind PERM: Enumerating Gene Orders
# =====================================================================
#
# THE PROBLEM
#   The file has one number n. List every possible ORDER of the numbers 1..n,
#   and first print how many orders there are.
#
#   Rosalind sample: 3
#       6            <- the count (3 * 2 * 1)
#       1 2 3
#       1 3 2
#       2 1 3
#       2 3 1
#       3 1 2
#       3 2 1
#
# ---------------------------------------------------------------------
# THE BIG IDEA: LET itertools.permutations DO THE WORK
# ---------------------------------------------------------------------
#   permutations(range(1, n + 1)) hands you every ordering of 1..n, one tuple at a time.
#   Wrap it in list() so we can count it with len() AND loop over it again later.
#   (Without list(), it's a one-time stream: once you've looped over it, it's empty.)
#
# WHEN TO USE THIS AGAIN
#   Any "list every ordering / arrangement" problem -> itertools.permutations.
#   If only the COUNT is needed, don't build them all - just multiply (see PPER).
#   If repeats are allowed ("AA", "AC" ...) you want itertools.product instead (see LEXV).
# =====================================================================

from itertools import permutations   # import just the one tool we need


# ---------------------------------------------------------------------
# STEP 1: READ n
# The file looks like:
#     3
# ---------------------------------------------------------------------
# NOTE: hard-coded path to the Downloads folder (and a "(1)" duplicate-download name).
# This only works on this one laptop - other scripts just use "rosalind_xxx.txt" next to the script.
with open ("C:/Users/zaych/downloads/rosalind_perm (1).txt") as f:
   n = int(f.read())     # int() ignores the newline at the end, so no .strip() needed

# This code will list the permutations of any given number n

# n = int(s) # (old line, left from an earlier version) placed the number from the file in n
per = range(n, n + 1) # NOT USED anywhere below - leftover; safe to ignore (it's just the single number n)


# ---------------------------------------------------------------------
# STEP 2: BUILD EVERY ORDERING OF 1..n
# ---------------------------------------------------------------------
# range(1, n + 1) = 1, 2, ..., n   (stops BEFORE n + 1)
# permutations(...) gives tuples like (1, 2, 3), (1, 3, 2), ...
# list(...) saves them all so we can use them more than once
perms = list(permutations(range(1, n + 1)))

print(len(perms))        # how many orderings (n! = n factorial)

for p in perms:
   print(*p)             # * unpacks the tuple -> "1 2 3" with spaces, no ( ) or commas


# ---------------------------------------------------------------------
# STEP 3: ALSO SAVE THE ANSWER TO A FILE (easier to copy into Rosalind when it's long)
# ---------------------------------------------------------------------
with open("perm_answer.txt", "w") as out:      # "w" = write mode (creates/overwrites the file)
    out.write(str(len(perms)) + "\n")          # write() only takes TEXT, so str() the number first
    for p in perms:
        # map(str, p) turns every number in p into text; " ".join glues them with spaces
        # (print(*p) does this for you, but write() doesn't)
        out.write(" ".join(map(str, p)) + "\n")


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   from itertools import permutations   import one tool from a module
#   permutations(seq)                    every ordering of seq, as tuples
#   list(...)                            save a one-time stream as a real list you can reuse
#   len(x)                               how many items (like .size() in Java, length() in R)
#   print(*p)                            print items with spaces, no brackets
#   str(x)                               number -> text
#   map(str, p)                          apply str to every item (like sapply in R)
#   " ".join(...)                        glue strings together with a space between
#   open(path, "w") / out.write(...)     write text to a file (add "\n" yourself)
# ---------------------------------------------------------------------
