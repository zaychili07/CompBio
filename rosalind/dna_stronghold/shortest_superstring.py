# =====================================================================
# Rosalind LONG: Genome Assembly as Shortest Superstring
# =====================================================================
#
# THE PROBLEM
#   Given up to 50 DNA pieces (FASTA), glue them back into the one string they came from.
#   Like overlapping torn strips of paper: line up the overlaps and glue.
#   Rosalind's promise: pieces that belong next to each other overlap by MORE THAN HALF their length,
#   so there's only one right way to glue - no guessing.
#   Rosalind sample:
#       ATTAGACCTG, CCTGCCGGAA, AGACCTGCCG, GCCGGAATAC -> ATTAGACCTGCCGGAATAC
#
# ---------------------------------------------------------------------
# THE BIG IDEA: GREEDY GLUING, ON BOTH SIDES
# ---------------------------------------------------------------------
#   Start with one piece as the "superstring". Then repeat until the pile is empty:
#     find any piece in the pile that overlaps the superstring by more than half,
#     glue it on (to the RIGHT end or the LEFT end), and remove it from the pile.
#   "Greedy" = take the first good move you see and never undo it. That's only safe here
#   because of Rosalind's more-than-half promise (only one correct neighbor exists).
#
#   I solved the sample on paper first: AGACCTGCCG glued first (overlap AGACCTG = 7 letters),
#   NOT CCTGCCGGAA (only CCTG = 4, not more than half) - the biggest overlap wins, not list order.
#   Paper trace (start = ATTAGACCTG):
#       ATTAGACCTG
#          AGACCTGCCG          overlap AGACCTG (7)  -> ATTAGACCTGCCG
#             CCTGCCGGAA       overlap CCTGCCG (7)  -> ATTAGACCTGCCGGAA
#                GCCGGAATAC    overlap GCCGGAA (7)  -> ATTAGACCTGCCGGAATAC
#
#   Why the LEFT side too: the first piece in the file isn't always the leftmost one,
#   so some pieces have to be glued on the FRONT:
#       superstring:      CCTGCCGGAA
#       piece:     AGACCTGCCG            piece's end CCTGCCG == superstring's start
#       result:    AGA + CCTGCCGGAA  ->  AGACCTGCCGGAA
#
# WHEN TO USE THIS AGAIN
#   Genome/read assembly from overlapping fragments; any "check if the end of A matches the
#   start of B" problem (overlap graphs, GRPH). The slice comparisons s[-L:] == t[:L] are the core.
# =====================================================================


# ---------------------------------------------------------------------
# STEP 1: READ THE FASTA FILE INTO A LIST OF DNA PIECES
# The file looks like:
#     >Rosalind_56
#     ATTAGACCTG
#     >Rosalind_57
#     CCTGCCGGAA
#     ...
# ---------------------------------------------------------------------
with open("rosalind_long.txt") as f:
    s = f.read().split(">")[1:]        # [1:] skips the empty "" before the first ">"

seqs = []                              # a list is enough - the answer doesn't need the names
for records in s:
    lines = records.strip().split("\n")   # split ONE record into its lines ("\n", not ">")
    name = lines[0]                       # the name (not used here, but this is where it lives)
    dna = "".join(lines[1:])              # glue the wrapped DNA lines into one string
    seqs.append(dna)

print(len(seqs))   # check: should be the number of pieces in the file (50 for mine)
                   # (debug line - remove it before pasting the answer into Rosalind)


# ---------------------------------------------------------------------
# STEP 2: GLUE THE PIECES TOGETHER
# ---------------------------------------------------------------------
superstring = seqs.pop(0)   # take the first piece OUT of the pile - that's where we start
                            # (pop(0) removes item 0 and hands it to you, like ArrayList.remove(0))

while seqs:                 # keep going while the pile isn't empty (an empty list counts as False)
    for piece in seqs:      # check every piece still in the pile - not just the "next" one
        glued = False       # did this piece fit anywhere?

        # try overlap lengths from biggest down to just over half the piece
        # (10-letter piece -> tries 9, 8, 7, 6)
        # // = whole-number division (like int / int in Java): 10 // 2 = 5, and range stops before 5
        for L in range(len(piece) - 1, len(piece) // 2, -1):

            # RIGHT side: end of superstring == start of piece
            # superstring[-L:] = the LAST L letters (negative index counts from the end)
            # piece[:L]        = the FIRST L letters
            # ATTAGACCTG + AGACCTGCCG -> add only the leftover "CCG"
            if superstring[-L:] == piece[:L]:
                superstring = superstring + piece[L:]   # add only the part that doesn't overlap
                glued = True
                break

            # LEFT side: end of piece == start of superstring
            # needed because the first piece in the file isn't always the leftmost one
            # (16 of my 50 pieces went on the left)
            if piece[-L:] == superstring[:L]:
                # piece[:-L] = everything EXCEPT the overlap; it goes on the FRONT
                superstring = piece[:-L] + superstring
                glued = True
                break

        if glued:
            seqs.remove(piece)   # used it - take it out of the pile so it's never glued twice
            break                # start checking the pile again with the new, longer superstring
                                 # (also important: never change a list while a for loop is still
                                 #  walking it - breaking right after remove() keeps this safe)

# Bug I hit: I forgot the right-side glue line, so pieces got removed WITHOUT adding their letters.
#   The pieces that should attach to them never matched, the pile never emptied -> infinite loop.
# Same danger in general: if NO piece in the pile can glue on, the while loop never ends.
#   Rosalind's promise prevents that, but on other data you'd want a safety check.

# Printed only ONCE, after the while loop is done (lined up with "while", not inside it)
print(superstring)


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   .split(">")[1:]          split FASTA into records, drop the empty first piece
#   list.pop(0)              remove item 0 from a list AND get it back
#   while seqs:              loop while the list is non-empty (empty list = False)
#   list.remove(x)           remove the first item equal to x
#   a // b                   whole-number division (rounds down)
#   range(big, small, -1)    count down from big to small+1
#   s[-L:]                   the last L characters
#   s[:L] / s[L:]            the first L characters / everything after the first L
#   s[:-L]                   everything except the last L characters
#   flag + break             glued tells the outer for loop whether the inner loop succeeded
# ---------------------------------------------------------------------
