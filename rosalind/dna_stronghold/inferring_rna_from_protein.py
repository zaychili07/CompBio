# =====================================================================
# Rosalind MRNA: Inferring mRNA from Protein
# =====================================================================
#
# THE PROBLEM
#   PROT went RNA -> protein. MRNA goes backwards, but we only COUNT how many
#   different RNA strings could have made the given protein. Give the answer modulo 1,000,000.
#   Rosalind sample: MA -> 12
#
# ---------------------------------------------------------------------
# THE BIG IDEA: COUNT CHOICES, THEN MULTIPLY
# ---------------------------------------------------------------------
#   Most amino acids have several codons. Each letter's codon is an independent choice, so:
#       total = (codons for letter 1) x (codons for letter 2) x ... x (3 stop codons)
#   Example "MA": M has 1 codon, A has 4, Stop has 3 -> 1 x 4 x 3 = 12
#   The real answer is astronomically big, so take "% 1_000_000" after EVERY multiply.
#   That's allowed: (a x b) % m == ((a % m) x b) % m, so trimming early gives the same remainder.
#
# WHEN TO USE THIS AGAIN
#   "How many ways...?" with independent choices -> multiply the number of options per step.
#   Any huge-count problem that says "modulo m" -> apply % m inside the loop.
#   The dictionary counting pattern (dict.get(key, 0) + 1) is useful everywhere.
# =====================================================================


# ---------------------------------------------------------------------
# STEP 1: READ THE PROTEIN
# The file is one long line of amino acid letters, e.g.  MA
# ---------------------------------------------------------------------
with open ("rosalind_mrna.txt") as f:
    protein = f.read().strip()   # strip() removes the line break at the end
#print(protien)


# ---------------------------------------------------------------------
# STEP 2: READ THE CODON TABLE (same file and code as PROT)
# split() -> ['UUU', 'F', 'CUU', 'L', ...]  (codon, letter, codon, letter...)
# ---------------------------------------------------------------------
with open("rna_codon_table.txt") as f:
    parts = f.read().split()


# ---------------------------------------------------------------------
# STEP 3: COUNT HOW MANY CODONS EACH LETTER HAS (the counting pattern)
# Result looks like: {'F': 2, 'L': 6, 'I': 3, 'M': 1, ..., 'Stop': 3}
# Key the dictionary by the LETTER (amino), because Step 4 looks up letters.
# Lesson: keying by codon caused KeyError: 'M' (and when you rename, change every use - F2 in VS Code)
# ---------------------------------------------------------------------
table = {}
for i in range(0, len(parts), 2):   # step 2: i lands on every codon
        codon = parts[i]            # the codon, e.g. 'GCU'
        amino = parts[i + 1]        # the letter, e.g. 'A'
        # The counting pattern (memorize this one):
        #   dict[key] = dict.get(key, 0) + 1
        # .get(key, 0) gives the current count, or 0 if the key isn't there yet,
        # so the first time a letter shows up it doesn't crash.
        # (Java: map.getOrDefault(key, 0) + 1.  R: table() does this counting for you.)
        table[amino] = table.get(amino, 0) + 1


# ---------------------------------------------------------------------
# STEP 4: MULTIPLY THE COUNTS FOR EVERY LETTER IN THE PROTEIN
# Loop STRAIGHT over the string: letter = 'M', then 'A', ... (no range, no index).
# Use THIS loop's variable (letter). After a loop ends, its variables keep their LAST
# value, so codon/amino from Step 3 are leftovers ('GGG' / 'G', the last table entry),
# which is why earlier tries printed GGGG and 4.
# (Unlike Java, a Python loop variable does NOT disappear when the loop ends.)
# ---------------------------------------------------------------------
total = 1                                         # start at 1 for multiplying (0 would wipe everything)
for letter in protein:
     total = total * table[letter] % 1_000_000    # old total x this letter's count, keep the remainder
                                                  # % = remainder; 1_000_000 is just 1000000 written readably
                                                  # * and % run left to right: (total * count) % 1_000_000

# Every RNA ends with a stop codon, and there are 3 to choose from.
total = total * table["Stop"] % 1_000_000

print(total)


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   .strip() / .split()          trim a string / split on whitespace
#   range(0, len(parts), 2)      0, 2, 4, ... (walk a list in pairs)
#   d.get(key, 0)                value for key, or 0 if key is missing (no crash)
#   d[key] = d.get(key, 0) + 1   THE counting pattern
#   for letter in "MA":          loop over the characters of a string
#   a % m                        remainder (keeps huge numbers small)
#   1_000_000                    underscores in numbers are ignored; just for readability
# ---------------------------------------------------------------------
