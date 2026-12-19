# =====================================================================
# Rosalind LCSM: Finding a Shared Motif
# =====================================================================
#
# THE PROBLEM
#   Given up to 100 DNA strings (FASTA), find the LONGEST piece that appears in EVERY string.
#   If there's a tie, any one of the longest is accepted.
#   Rosalind sample: GATTACA, TAGACCA, ATACA -> TA   (AC and CA are also right)
#
# ---------------------------------------------------------------------
# THE BIG IDEA: LONGEST-FIRST SEARCH, STOP AT THE FIRST HIT
# ---------------------------------------------------------------------
#   My paper idea: take pieces from the SHORTEST string (a shared piece has to fit inside
#   every string, so that's the smallest pile to search), try the LONGEST pieces first,
#   and the first piece found in every string is the answer.
#   Because we go longest -> shortest, the first hit is automatically the longest one,
#   so we can stop right away instead of checking everything and keeping a "best so far".
#
#   Worked example with the sample (shortest = ATACA, 5 letters):
#       length 5: ATACA                          -> not in GATTACA          -> no
#       length 4: ATAC, TACA                     -> each missing somewhere  -> no
#       length 3: ATA, TAC, ACA                  -> each missing somewhere  -> no
#       length 2: AT -> not in TAGACCA ... TA -> in all three!  -> print TA, stop
#
# WHEN TO USE THIS AGAIN
#   "Find the longest / biggest X that satisfies a test": try candidates biggest-first and
#   stop at the first one that passes. Also: all(...) for "does EVERY item pass?", and the
#   flag + two breaks pattern whenever you need to escape nested loops.
# =====================================================================


# ---------------------------------------------------------------------
# STEP 1: READ THE FASTA FILE INTO A LIST OF DNA STRINGS
# The file looks like:
#     >Rosalind_1
#     GATTACA
#     >Rosalind_2
#     TAGACCA
#     ...
# Splitting on ">" gives ['', 'Rosalind_1\nGATTACA\n', 'Rosalind_2\nTAGACCA\n', ...]
# ---------------------------------------------------------------------
with open("rosalind_lcsm.txt") as f:
    s = f.read().split(">")[1:]   # [1:] = item 1 and everything after (NOT [:1] = only the empty item 0)
                                  # the colon is where "everything" goes

seqs = []
for records in s:
    lines = records.strip().split("\n")   # one record -> [name, dna line, dna line, ...]
    dna = "".join(lines[1:])      # glue the wrapped DNA lines into one string
    seqs.append(dna)


# ---------------------------------------------------------------------
# STEP 2: THE SHORTEST STRING = WHERE CANDIDATE PIECES COME FROM
# ---------------------------------------------------------------------
# min alone would compare strings ALPHABETICALLY; key=len makes it compare by LENGTH
#   (key = "compare using this function's result", like a Comparator in Java or which.min(nchar(x)) in R)
# (done once, AFTER the loop - it doesn't need to be recalculated every pass)
shortest = min(seqs, key=len)


# ---------------------------------------------------------------------
# STEP 3: TRY EVERY PIECE, LONGEST FIRST
# ---------------------------------------------------------------------
found = False                                   # flag: have we found the answer yet?

# count DOWN: whole string first, then shorter (the stop value 0 is never reached, so the last length is 1)
for length in range(len(shortest), 0, -1):
    for start in range(len(shortest) - length + 1):     # every starting spot (same sliding window as SUBS)
                                                        # +1 because range stops BEFORE its end
        piece = shortest[start : start + length]        # `length` letters starting at `start`

        # all(...) is True only if EVERY string contains the piece
        # piece in seq -> True/False for one string; for seq in seqs -> ask it for every string
        # (like R's all(sapply(seqs, ...)), or a Java loop that returns false on the first miss;
        #  all() also stops early at the first False)
        # `piece in seq` on strings = "is piece a substring of seq?" (like Java's seq.contains(piece))
        if all(piece in seq for seq in seqs):
            print(piece)
            found = True
            break           # break only leaves the INNER loop (start)...

    if found:               # ...so the outer loop checks the flag (lined up with "for start")
        break               # and leaves too - two loops, two breaks (same idea as `glued` in LONG)
                            # (Python has no labeled break like Java's `break outer;`, hence the flag)

# Bug I hit: print(length, piece) at column 0 ran only ONCE after the loops -> only "1 A" printed.
#   It has to be indented inside the loop to run every pass.


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   .split(">")[1:]              split FASTA into records, drop the empty piece before the first ">"
#   "".join(lines[1:])           glue the DNA lines of one record together
#   min(list, key=len)           the item with the smallest length (not alphabetically smallest)
#   range(big, 0, -1)            count DOWN: big, big-1, ..., 1
#   s[start : start + length]    slice: `length` letters starting at `start`
#   piece in seq                 substring check on strings
#   all(test for x in list)      True only if the test passes for EVERY item
#   flag = False ... break       escape two nested loops: inner break + flag check + outer break
# ---------------------------------------------------------------------
