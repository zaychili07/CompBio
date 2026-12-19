# =====================================================================
# Rosalind CONS: Consensus and Profile
# =====================================================================
#
# THE PROBLEM
#   You get several DNA strings, all the SAME length (FASTA).
#   Stack them and go COLUMN by column:
#       profile   = how many A, C, G, T are in each column
#       consensus = the most common letter in each column
#   Output: the consensus string, then "A: 5 1 0 ..." rows in the order A, C, G, T
#
#   Tiny example:
#       ATCC
#       AGCA
#       TTCA
#       ----            column 0  column 1  column 2  column 3
#       A: 2 0 0 2      A=2       A=0       A=0       A=2
#       C: 0 0 3 1      ...
#       G: 0 1 0 0
#       T: 1 2 0 0
#       consensus: ATCA  (most common letter per column)
#
# ---------------------------------------------------------------------
# THE BIG IDEA: A TABLE OF COUNTERS, THEN A RUNNING MAX PER COLUMN
# ---------------------------------------------------------------------
#   1) Make 4 lists of zeros (one per letter), each with one slot per column.
#   2) For every string, for every column, add 1 to that letter's slot.
#   3) For each column, find the letter with the biggest count.
#
# WHEN TO USE THIS AGAIN
#   Anything "per position across many aligned sequences": profiles, consensus, motif scoring
#   (later: profile-most-probable k-mers, position weight matrices).
#   The running-max pattern (start with a guess, replace it when something beats it) is general.
# =====================================================================


# ---------------------------------------------------------------------
# STEP 1: READ THE FASTA FILE (same as GC)
# The file looks like:
#     >Rosalind_1
#     ATCCAGCT
#     >Rosalind_2
#     GGGCAACT
#     ...
# ---------------------------------------------------------------------
with open ("rosalind_cons.txt") as f:
    records = f.read().split(">")[1:]   # split on ">" ; [1:] drops the empty piece before the first ">"


table = []   # a list of every DNA sequence
for record in records:
    lines = record.strip().split("\n")
    name = lines[0]                 # index 0 = the name (not needed here)
    seq = "".join(lines[1:])        # [1:] = everything FROM index 1 on = the DNA ([:1] would be just the name)
    table.append(seq)


# ---------------------------------------------------------------------
# STEP 2: THE PROFILE MATRIX
# ---------------------------------------------------------------------
n = len(table[1])   # length of one sequence (they're all the same length)
                    # note: table[0] would be the safer pick - table[1] crashes if the file has only 1 string

# each letter gets its OWN list of n zeros = one counter per column
# [0] * n -> [0, 0, 0, ...]   (0 * n would just be 0, the brackets matter)
# A dictionary of lists: count["A"] is A's row of the profile (like a named list of vectors in R)
count = {"A" : [0] * n, "C" : [0] * n, "G" :[0] * n, "T" : [0] * n}

for seq in table:              # outer loop: each sequence
    for i in range(n):         # inner loop: each column (need the index i to pick the slot)
        letter = seq[i]        # the letter in this sequence at column i
        # two lookups: count[letter] = that letter's list, [i] = this column's slot
        # (like counts.get(letter)[i]++ in Java)
        count[letter][i] = count[letter][i] + 1


# ---------------------------------------------------------------------
# STEP 3: THE CONSENSUS (running-max pattern, like best_gc in GC)
# ---------------------------------------------------------------------
consensus = []
for i in range(n):
    best_letter = "A"                  # start with A, then see if anything beats it
    for letter in "ACGT":              # loop over a string you type yourself: A, C, G, T
        if count[letter][i] > count[best_letter][i]:   # [i] on BOTH sides (compare numbers, not lists)
            best_letter = letter       # remember the LETTER with the biggest count
                                       # (> not >=, so on a tie the earlier letter wins - any is accepted)
    consensus.append(best_letter)


# ---------------------------------------------------------------------
# STEP 4: PRINT IN THE EXACT FORMAT
# ---------------------------------------------------------------------
print("". join(consensus))             # "".join glues ['A','T',...] into "AT..." (the LEXF trick)
for letter in "ACGT":                  # order MATTERS here: A, C, G, T ("ACTG" got rejected)
    print(letter + ":", *count[letter])   # "A:" then * unpacks the list -> numbers with spaces
# Paste ALL of the output into Rosalind: the consensus line AND the four rows


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   .split(">")[1:]              split FASTA into records, drop the empty first piece
#   lines[1:] / lines[:1]        everything from index 1 on / only index 0 (as a list)
#   [0] * n                      a list of n zeros
#   {"A": [...], ...}            a dictionary whose values are lists
#   count[letter][i]             two lookups: dictionary key, then list index
#   for letter in "ACGT":        loop over characters of a string you typed
#   "".join(list)                glue a list of letters into one string
#   print("A:", *lst)            print a label then the list items with spaces
# ---------------------------------------------------------------------
