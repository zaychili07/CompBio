# ex3: this code complements stands of DNA (corrected)
with open ("rosalind_revc.txt") as f:
    s = f.read().strip()
pair = {"A" : "T", "T" : "A", "C" : "G", "G" : "C"}
comp = ""
rev = s[::-1] # reverses the string
for base in rev:
    comp += pair[base]

print (comp)