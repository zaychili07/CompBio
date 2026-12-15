from itertools import product

with open("rosalind_lexf.txt") as f:   #import file
    lines = f.read().split("\n") #read and split the information

alphabet = lines[0].split() # line = 0 alphabet, line = 1 the number
n = int(lines[1]) # the next line in the file is the number n

with open("rosalind_lexf_answers.txt", "w") as out: #make a file for it
    for p in product(alphabet, repeat = n):
        out.write("".join(p) + "\n")