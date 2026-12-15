# Rosalind CONS: Consensus and Profile
# Stack all the DNA strings (same length) and go COLUMN by column:
#   profile   = how many A, C, G, T are in each column
#   consensus = the most common letter in each column
# Output: the consensus string, then "A: 5 1 0 ..." rows in the order A, C, G, T

# --- Step 1: read the FASTA file (same as GC) ---
with open ("rosalind_cons.txt") as f:
    records = f.read().split(">")[1:]   # split on ">" ; [1:] drops the empty piece before the first ">"


table = []   # a list of every DNA sequence
for record in records:
    lines = record.strip().split("\n")
    name = lines[0]                 # index 0 = the name (not needed here)
    seq = "".join(lines[1:])        # [1:] = everything FROM index 1 on = the DNA ([:1] would be just the name)
    table.append(seq)


# --- Step 2: the profile matrix ---
n = len(table[1])   # length of one sequence (they're all the same length)

# each letter gets its OWN list of n zeros = one counter per column
# [0] * n -> [0, 0, 0, ...]   (0 * n would just be 0, the brackets matter)
count = {"A" : [0] * n, "C" : [0] * n, "G" :[0] * n, "T" : [0] * n}

for seq in table:              # outer loop: each sequence
    for i in range(n):         # inner loop: each column (need the index i to pick the slot)
        letter = seq[i]        # the letter in this sequence at column i
        # two lookups: count[letter] = that letter's list, [i] = this column's slot
        count[letter][i] = count[letter][i] + 1


# --- Step 3: the consensus (running-max pattern, like best_gc in GC) ---
consensus = []
for i in range(n):
    best_letter = "A"                  # start with A, then see if anything beats it
    for letter in "ACGT":              # loop over a string you type yourself: A, C, G, T
        if count[letter][i] > count[best_letter][i]:   # [i] on BOTH sides (compare numbers, not lists)
            best_letter = letter       # remember the LETTER with the biggest count
    consensus.append(best_letter)


# --- Step 4: print in the exact format ---
print("". join(consensus))             # "".join glues ['A','T',...] into "AT..." (the LEXF trick)
for letter in "ACGT":                  # order MATTERS here: A, C, G, T ("ACTG" got rejected)
    print(letter + ":", *count[letter])   # "A:" then * unpacks the list -> numbers with spaces
# Paste ALL of the output into Rosalind: the consensus line AND the four rows
