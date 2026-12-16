# Rosalind GRPH: Overlap Graphs
# Given DNA strings in FASTA format, draw an arrow A -> B when
#   the LAST k letters of A == the FIRST k letters of B   (and A is not B)
# k is always 3 here (the problem calls it O_3), so it's NOT in the file.
# Print every arrow as two names: "Rosalind_0498 Rosalind_2391"
# Example: ...AAATTT and TTTCCC... -> TTT == TTT -> arrow

# --- Step 1: read the FASTA file into a dictionary (name -> dna) ---
with open("rosalind_grph.txt") as f:
    s = f.read().split(">")[1:]   # one piece per record; [1:] drops the empty "" before the first ">"
                                  # (NOT [:1] - that keeps ONLY the first piece)

k = 3
seqs = {}                         # empty dictionary, made ONCE, BEFORE the loop

for record in s:
    # everything that's different for each record gets built INSIDE the loop
    lines = record.strip().split("\n")   # break this one record into its lines
    name = lines[0]                      # first line = the name (Rosalind_xxxx)
    dna = "".join(lines[1:])             # the DNA is wrapped over several lines - glue it into one string
    seqs[name] = dna                     # save it: name -> dna


# --- Step 2: compare every string A with every string B (a loop inside a loop) ---
# Careful: a and b are the NAMES (the keys). The DNA is seqs[a] and seqs[b] (the values).
for a in seqs:
    for b in seqs:
        # a != b       -> don't connect a string to itself
        # [-k:]        -> last 3 letters of A's DNA
        # [:k]         -> first 3 letters of B's DNA
        # ==           -> COMPARE (not += , which changes things)
        # if, not while -> it's a one-time yes/no check, not a repeat
        if a != b and seqs[a][-k:] == seqs[b][:k]:
            print(a, b)          # Rosalind wants the NAMES, not the DNA
