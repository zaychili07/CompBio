with open ("rosalind_hamm.txt") as f:
    a = f.read().split() #split the two lines

s = a[0] #empty strings for each line
t = a[1]
mismatch = 0 # has to start at 0
for x, y in zip(s, t): #count the dna sequence
    if x != y:
        mismatch += 1  # if the same letters in the two sequences

print(mismatch) #prints the sum of s and t that are in common
        