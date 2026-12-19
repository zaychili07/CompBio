# =====================================================================
# Rosalind PROT: Translating RNA into Protein
# =====================================================================
#
# THE PROBLEM
#   You get one long RNA string. Translate it into a protein string, the way a ribosome does.
#   Rosalind sample:
#       AUGGCCAUGGCGCCCAGAACUGAGAUCAAUAGUACCCGUAUUAACGGGUGA
#   answer:
#       MAMAPRTEINSTRING
#
# ---------------------------------------------------------------------
# THE BIG IDEA: READ 3 LETTERS AT A TIME, LOOK EACH ONE UP
# ---------------------------------------------------------------------
#   A codon = 3 RNA letters. Each codon stands for one amino acid letter (or "Stop").
#       AUG GCC AUG GCG ... UGA
#        M   A   M   A  ... Stop  -> MAMA...
#   1) Build a lookup table codon -> amino acid (a dictionary).
#   2) Walk the RNA in steps of 3, look each codon up, glue the letters together.
#   3) Stop as soon as you hit a stop codon.
#
# WHEN TO USE THIS AGAIN
#   Any "translate / decode / look up" problem: build a dictionary once, then look things up.
#   The codon table and the "step by 3" loop come back in MRNA, ORF, and SPLC.
# =====================================================================


# ---------------------------------------------------------------------
# STEP 1: READ THE RNA
# The file is one long line, e.g.  AUGGCCAUGGCGCCCAGAACUGAG...
# ---------------------------------------------------------------------
with open ("rosalind_prot.txt") as f:
    rna = f.read().strip()     # strip() removes the line break at the end (like trimws() in R)


# ---------------------------------------------------------------------
# STEP 2: BUILD THE CODON TABLE (a dictionary)
# The table file looks like:
#     UUU F      CUU L      AUU I      GUU V
#     UUC F      CUC L      ...
# split() with no argument breaks on ANY whitespace, so it all becomes one flat list:
#     ['UUU', 'F', 'CUU', 'L', ...]   -> codon, letter, codon, letter, ...
# (The file must START with "UUU F"; a title line throws the pairs off by one.)
# ---------------------------------------------------------------------
with open ("rna_codon_table.txt") as f:
    parts = f.read().split()

# A dictionary maps a key to a value, like a Java HashMap or a named vector in R.
# Walk the list 2 at a time: the item at i is a codon, the item at i + 1 is its letter.
table = {}                          # {} = an empty dictionary
for i in range(0, len(parts), 2):   # range(start, stop, STEP): i = 0, 2, 4, ...
    codon = parts[i]                # e.g. 'UUU'
    amino = parts[i + 1]            # e.g. 'F'
    table[codon] = amino            # store it: table['UUU'] = 'F'  (like map.put("UUU", "F"))


# ---------------------------------------------------------------------
# STEP 3: TRANSLATE, ONE CODON AT A TIME
# ---------------------------------------------------------------------
protien = ""                        # start with an empty protein
for i in range(0, len(rna), 3):     # jump 3 letters at a time: i = 0, 3, 6, ...
    codon = rna[i:i + 3]            # slice [start:stop]: the stop MOVES with i (0:3, 3:6, 6:9)
                                    # stop is NOT included, so [0:3] = letters 0, 1, 2 (like substring)
                                    # careful: rna[i::3] would be a STEP, not 3 letters
    amino = table[codon]            # look it up in the DICTIONARY (not the raw parts list)

    if amino == "Stop":             # UAA, UAG and UGA say "Stop" in the table
        break                       # break = leave the loop right now (same as Java)
    protien = protien + amino       # + glues strings together: "MA" + "M" -> "MAM"

print(protien)                      # sample answer: MAMAPRTEINSTRING


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   .strip()                 remove spaces/newlines from both ends of a string
#   .split()                 split on any whitespace into a list
#   {}                       an empty dictionary (key -> value), like a Java HashMap
#   table[key] = value       add or overwrite an entry
#   table[key]               look up a value (crashes with KeyError if the key isn't there)
#   range(start, stop, step) count from start up to (not including) stop, jumping by step
#   s[i:i + 3]               slice: 3 letters starting at i
#   break                    leave the loop immediately
#   "a" + "b"                glue strings together
# ---------------------------------------------------------------------
