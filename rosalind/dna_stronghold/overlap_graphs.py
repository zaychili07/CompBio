# =====================================================================
# Rosalind GRPH: Overlap Graphs
# =====================================================================
#
# THE PROBLEM
#   The file has several DNA strings in FASTA format (a ">name" line, then the DNA).
#   Draw an arrow A -> B when
#       the LAST k letters of A == the FIRST k letters of B   (and A is not B)
#   k is always 3 here (the problem calls it O_3), so it's NOT in the file.
#   Print every arrow as two names on one line: "Rosalind_0498 Rosalind_2391"
#
#   Rosalind sample (shortened):
#       Rosalind_0498  AAATAAA        Rosalind_2391  AAATTTT
#       Rosalind_2323  TTTTCCC        Rosalind_0442  AAATCCC
#       Rosalind_5013  GGGTGGG
#   -> Rosalind_0498 Rosalind_2391     (AAA at the end == AAA at the start)
#      Rosalind_0498 Rosalind_0442
#      Rosalind_2391 Rosalind_2323     (TTT == TTT)
#
# ---------------------------------------------------------------------
# THE BIG IDEA: READ FASTA INTO A DICTIONARY, THEN COMPARE EVERY PAIR
# ---------------------------------------------------------------------
#   1. Split the file at ">" so each record is its own chunk; store name -> DNA in a dictionary.
#   2. A loop inside a loop tries every (A, B) pair and checks the end of A vs the start of B.
#
# WHEN TO USE THIS AGAIN
#   - ANY FASTA file -> the Step 1 pattern (also used in GC content, CONS, LCSM...).
#   - "Compare every item with every other item" -> nested for-loops over the same collection.
#   - Ends/starts of strings -> s[-k:] (last k) and s[:k] (first k).
# =====================================================================


# ---------------------------------------------------------------------
# STEP 1: READ THE FASTA FILE INTO A DICTIONARY (name -> dna)
# The file looks like:
#     >Rosalind_0498
#     AAATAAA
#     >Rosalind_2391
#     AAATTTT
#     ...            (a long DNA string can be wrapped over several lines)
# ---------------------------------------------------------------------
with open("rosalind_grph.txt") as f:
    s = f.read().split(">")[1:]   # one piece per record; [1:] drops the empty "" before the first ">"
                                  # (NOT [:1] - that keeps ONLY the first piece. Easy to mix up!)

k = 3                             # overlap length (fixed by the problem, not in the file)
seqs = {}                         # empty dictionary, made ONCE, BEFORE the loop
                                  # (inside the loop it would be wiped out on every pass)

for record in s:
    # everything that's different for each record gets built INSIDE the loop
    lines = record.strip().split("\n")   # break this one record into its lines
    name = lines[0]                      # first line = the name (Rosalind_xxxx)
    dna = "".join(lines[1:])             # the DNA is wrapped over several lines - glue it into one string
    seqs[name] = dna                     # save it: name -> dna


# ---------------------------------------------------------------------
# STEP 2: COMPARE EVERY STRING A WITH EVERY STRING B (a loop inside a loop)
# Looping over a dictionary gives you its KEYS.
# Careful: a and b are the NAMES (the keys). The DNA is seqs[a] and seqs[b] (the values).
# ---------------------------------------------------------------------
for a in seqs:
    for b in seqs:
        # a != b       -> don't connect a string to itself
        # [-k:]        -> last 3 letters of A's DNA (negative numbers count from the END)
        # [:k]         -> first 3 letters of B's DNA
        # ==           -> COMPARE (not += , which changes things)
        # if, not while -> it's a one-time yes/no check, not a repeat
        # and          -> Python spells Java's && as the word "and"
        if a != b and seqs[a][-k:] == seqs[b][:k]:
            print(a, b)          # Rosalind wants the NAMES, not the DNA


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   split(">")[1:]       split FASTA into records, dropping the empty first piece
#   lst[1:]              everything from position 1 to the end (NOT [:1], which is just the first item)
#   .strip()             remove spaces/newlines from both ends
#   "".join(lines)       glue a list of strings into one string with nothing between
#   d = {} / d[k] = v    make an empty dictionary / store a value under a key
#   for key in d:        loop over a dictionary's keys
#   s[-k:] / s[:k]       last k / first k letters
#   and, !=              Java's && and != (and == compares strings directly)
# ---------------------------------------------------------------------
