# exercise 1: counting DNA nucleotides
with open ("rosalind_dna.txt") as f:
  s =  f.read().strip()
count = {}
for base in s:
    if base in count:
        count[base] += 1
    else:
        count[base] = 1

print(count["A"],count["C"],count["G"],count["T"],)

#second try (exercise 1)
with open ("rosalind_dna.txt") as f:
    s = f.read().strip() #reads the file
count = {}
for base in s:
    if base in count:
        count[base] += 1 #counts the number of A, C, G, T
    else:
        count[base] = 1 # only if 1
print(count["A"],count["C"],count["G"],count["T"],)



