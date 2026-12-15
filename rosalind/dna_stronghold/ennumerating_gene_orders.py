from itertools import permutations

with open ("C:/Users/zaych/downloads/rosalind_perm (1).txt") as f:
   n = int(f.read())

# This code will provide permutations of any given number

# n = int(s) # places the number in file
per = range(n, n + 1) # number it 1 - 3

perms = list(permutations(range(1, n + 1)))

print(len(perms))

for p in perms:
   print(*p)

with open("perm_answer.txt", "w") as out:
    out.write(str(len(perms)) + "\n")
    for p in perms:
        out.write(" ".join(map(str, p)) + "\n")
