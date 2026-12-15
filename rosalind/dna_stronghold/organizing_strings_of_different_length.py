from itertools import *

with open ("/rosalind_lexv.txt") as f:
    s = f.read().split("\n")

l = []
n = s[0].split() # the first line (the sequence/ string)
m = int(s[1]) # second line (the number)

for k in range (1, m + 1):
    for p in product(n, repeat = k):
        l.append("".join(p))

def positions(word):
    return [n.index(letter) for letter in word]3

l = sorted(l, key = positions)

with open ("rosalind_lexv_answers.txt", "w") as out:
    for word in l:
        out.write(word + "\n" )