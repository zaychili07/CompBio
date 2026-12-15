with open ("rosalind_hamm.txt") as f:
    a = f.read().split() #split the two lines

s = a[0] # first string
t = a[1] # this is the second dna sequesnce
mismatch = 0 # has to start at 0 so the loop can count from 0 -> n 
for x, y in zip(s, t): #count the dna sequence, also the zip comares the two sequences (hence zip for zipper, not .zip file)
    if x != y:
        mismatch += 1  # adds one for every mismatch in the sequence

print(mismatch) #prints the sum of s and t that are in common
        