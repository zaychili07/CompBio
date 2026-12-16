# Rosalind LONG: Genome Assembly as Shortest Superstring
# Given up to 50 DNA pieces (FASTA), glue them back into the one string they came from.
# Like overlapping torn strips of paper: line up the overlaps and glue.
# Rosalind's promise: pieces that belong next to each other overlap by MORE THAN HALF their length,
#   so there's only one right way to glue - no guessing.
# Sample: ATTAGACCTG, CCTGCCGGAA, AGACCTGCCG, GCCGGAATAC -> ATTAGACCTGCCGGAATAC
# I solved the sample on paper first: AGACCTGCCG glued first (overlap AGACCTG = 7 letters),
#   NOT CCTGCCGGAA (only CCTG = 4, not more than half) - the biggest overlap wins, not list order.

# --- Step 1: read the FASTA file into a list of DNA pieces ---
with open("rosalind_long.txt") as f:
    s = f.read().split(">")[1:]        # [1:] skips the empty "" before the first ">"

seqs = []                              # a list is enough - the answer doesn't need the names
for records in s:
    lines = records.strip().split("\n")   # split ONE record into its lines ("\n", not ">")
    name = lines[0]                       # the name (not used here, but this is where it lives)
    dna = "".join(lines[1:])              # glue the wrapped DNA lines into one string
    seqs.append(dna)

print(len(seqs))   # check: should be the number of pieces in the file (50 for mine)


# --- Step 2: glue the pieces together ---
superstring = seqs.pop(0)   # take the first piece OUT of the pile - that's where we start
                            # (pop(0) removes item 0 and hands it to you)

while seqs:                 # keep going while the pile isn't empty (an empty list counts as False)
    for piece in seqs:      # check every piece still in the pile - not just the "next" one
        glued = False       # did this piece fit anywhere?

        # try overlap lengths from biggest down to just over half the piece
        # (10-letter piece -> tries 9, 8, 7, 6)
        for L in range(len(piece) - 1, len(piece) // 2, -1):

            # RIGHT side: end of superstring == start of piece
            # ATTAGACCTG + AGACCTGCCG -> add only the leftover "CCG"
            if superstring[-L:] == piece[:L]:
                superstring = superstring + piece[L:]   # add only the part that doesn't overlap
                glued = True
                break

            # LEFT side: end of piece == start of superstring
            # needed because the first piece in the file isn't always the leftmost one
            # (16 of my 50 pieces went on the left)
            if piece[-L:] == superstring[:L]:
                superstring = piece[:-L] + superstring  # piece[:-L] = everything EXCEPT the overlap, goes on the FRONT
                glued = True
                break

        if glued:
            seqs.remove(piece)   # used it - take it out of the pile so it's never glued twice
            break                # start checking the pile again with the new, longer superstring

# Bug I hit: I forgot the right-side glue line, so pieces got removed WITHOUT adding their letters.
#   The pieces that should attach to them never matched, the pile never emptied -> infinite loop.

# Printed only ONCE, after the while loop is done (lined up with "while", not inside it)
print(superstring)
