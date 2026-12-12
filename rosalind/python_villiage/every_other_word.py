# exercise 5: every other word
with open ("rosalind_ini5.txt") as f:
    lines = f.readlines()
    for line in lines[1::2]:
        print(line, end = "")
