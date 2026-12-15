# Rosalind MRNA: Inferring mRNA from Protein
# Idea: PROT went RNA -> protein. MRNA goes backwards, but we only COUNT how many
# different RNA strings could have made the protein. Most amino acids have several
# codons, so: total = (codons for letter 1) x (codons for letter 2) x ... x (3 stop codons)
# Example "MA": M has 1 codon, A has 4, Stop has 3 -> 1 x 4 x 3 = 12

# --- Step 1: read the protein ---
# One long line of amino acid letters. strip() removes the line break at the end.
with open ("rosalind_mrna.txt") as f:
    protein = f.read().strip()
#print(protien)

# --- Step 2: read the codon table (same file and code as PROT) ---
# split() -> ['UUU', 'F', 'CUU', 'L', ...]  (codon, letter, codon, letter...)
with open("rna_codon_table.txt") as f:
    parts = f.read().split()


# --- Step 3: COUNT how many codons each letter has (the counting pattern) ---
# NOTE: the names are swapped here. amino actually holds the codon (parts[i])
# and codon actually holds the letter (parts[i + 1]). It works, but rename
# them (codon / letter) so future-you isn't confused.
table = {}
for i in range(0, len(parts), 2):   # step 2: i lands on every codon
        codon = parts[i]            # really the codon, e.g. 'GCU'
        amino = parts[i + 1]        # really the letter, e.g. 'A'
        # The counting pattern (memorize this one):
        #   dict[key] = dict.get(key, 0) + 1
        # .get(key, 0) gives the current count, or 0 if the key isn't there yet,
        # so the first time a letter shows up it doesn't crash.
        table[codon] = table.get(codon, 0) + 1


# --- Step 4: multiply the counts for every letter in the protein ---
# Loop STRAIGHT over the string: letter = 'M', then 'A', ... (no range, no index).
# Use THIS loop's variable (letter). After a loop ends, its variables keep their LAST
# value, so codon/amino from Step 3 are leftovers ('G' / 'GGG'), which is why
# earlier tries printed GGGG and 4.
total = 1                                         # start at 1 for multiplying (0 would wipe everything)
for letter in protein:
     total = total * table[letter] % 1_000_000    # old total x this letter's count, keep the remainder
                                                  # % = remainder; 1_000_000 is just 1000000 written readably

# Every RNA ends with a stop codon, and there are 3 to choose from.
total = total * table["Stop"] % 1_000_000

print(total)