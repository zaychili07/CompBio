# Rosalind PROT: Translating RNA into Protein
# Idea: read the RNA 3 letters (one codon) at a time, look each codon up in the
# codon table, and stop at a stop codon. Like a ribosome.

# --- Step 1: read the RNA ---
# The file is one long line. strip() removes the line break at the end.
with open ("rosalind_prot.txt") as f:
    rna = f.read().strip()

# --- Step 2: build the codon table (a dictionary) ---
# The table file looks like: UUU F  CUU L  AUU I ...
# split() turns it into one list: ['UUU', 'F', 'CUU', 'L', ...]
# (The file must START with "UUU F"; a title line throws the pairs off by one.)
with open ("rna_codon_table.txt") as f:
    parts = f.read().split()

# A dictionary maps a key to a value, like a Java HashMap or a named vector in R.
# Walk the list 2 at a time: the item at i is a codon, the item at i + 1 is its letter.
table = {}
for i in range(0, len(parts), 2):   # range(start, stop, STEP): i = 0, 2, 4, ...
    codon = parts[i]                # e.g. 'UUU'
    amino = parts[i + 1]            # e.g. 'F'
    table[codon] = amino            # store it: table['UUU'] = 'F'


# --- Step 3: translate ---
protien = ""                        # start with an empty protein
for i in range(0, len(rna), 3):     # jump 3 letters at a time: i = 0, 3, 6, ...
    codon = rna[i:i + 3]            # slice [start:stop]: the stop MOVES with i (0:3, 3:6, 6:9)
                                    # careful: rna[i::3] would be a STEP, not 3 letters
    amino = table[codon]            # look it up in the DICTIONARY (not the raw parts list)

    if amino == "Stop":             # UAA, UAG and UGA say "Stop" in the table
        break                       # break = leave the loop right now
    protien = protien + amino       # + glues strings together: "MA" + "M" -> "MAM"

print(protien)                      # sample answer: MAMAPRTEINSTRING
