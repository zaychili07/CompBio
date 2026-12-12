# Ex2: Transcibing DNA to RNA: replace "T "with "U"
with open ("rosalind_rna.txt") as f:
    s = f.read().strip()
rna = ""

for base in s:
    if base == "T":
        rna += "U"
    else:
        rna += base
print(rna)
