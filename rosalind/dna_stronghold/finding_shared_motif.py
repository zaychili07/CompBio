# Rosalind LCSM: Finding a Shared Motif
# Given up to 100 DNA strings (FASTA), find the LONGEST piece that appears in EVERY string.
# If there's a tie, any one of the longest is accepted.
# Sample: GATTACA, TAGACCA, ATACA -> TA (AC and CA are also right)
# My paper idea: take pieces from the SHORTEST string (a shared piece has to fit inside every string,
#   so that's the smallest pile to search), try the LONGEST pieces first, and the first piece
#   found in every string is the answer.

# --- Step 1: read the FASTA file into a list of DNA strings ---
with open("rosalind_lcsm.txt") as f:
    s = f.read().split(">")[1:]   # [1:] = item 1 and everything after (NOT [:1] = only the empty item 0)
                                  # the colon is where "everything" goes

seqs = []
for records in s:
    lines = records.strip().split("\n")
    dna = "".join(lines[1:])      # glue the wrapped DNA lines into one string
    seqs.append(dna)

# --- Step 2: the shortest string = where candidate pieces come from ---
# min alone would compare strings ALPHABETICALLY; key=len makes it compare by LENGTH
# (done once, AFTER the loop - it doesn't need to be recalculated every pass)
shortest = min(seqs, key=len)


# --- Step 3: try every piece, longest first ---
found = False                                   # flag: have we found the answer yet?

for length in range(len(shortest), 0, -1):      # count DOWN: whole string first, then shorter (stop 0 is never reached)
    for start in range(len(shortest) - length + 1):     # every starting spot (same sliding window as SUBS)
        piece = shortest[start : start + length]        # `length` letters starting at `start`

        # all(...) is True only if EVERY string contains the piece
        # piece in seq -> True/False for one string; for seq in seqs -> ask it for every string
        if all(piece in seq for seq in seqs):
            print(piece)
            found = True
            break           # break only leaves the INNER loop (start)...

    if found:               # ...so the outer loop checks the flag (lined up with "for start")
        break               # and leaves too - two loops, two breaks (same idea as `glued` in LONG)

# Bug I hit: print(length, piece) at column 0 ran only ONCE after the loops -> only "1 A" printed.
#   It has to be indented inside the loop to run every pass.
