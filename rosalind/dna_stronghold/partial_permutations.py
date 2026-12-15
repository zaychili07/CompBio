# PPER - Partial Permutations
# Count the ways to pick k items from n when order matters: n * (n-1) * ... (k numbers total)
# Example: 21 7 -> 21*20*19*18*17*16*15, mod 1,000,000 = 51200
# Only the COUNT is needed, not the list (so no itertools like in PERM)

with open ("C:/Users/zaych/downloads/rosalind_pper (3).txt") as f: #reads file and split the numbers
    pperm = f.read().split()

t_1 = int(pperm[0]) #turns the string into an int  (n)
t_2 = int(pperm[1])  # (k)

total = 1 #starting at 1 -> multiplying by 1 changes nothing (0 would wipe everything out)

for i in range(t_1, t_1 - t_2, -1): # number in range start t_1, stop at t_1 - t_2, step -1
    # range stops BEFORE the stop value, so this gives exactly k numbers (21 down to 15)
    # i is the number that changes each pass -> multiply by i, not t_1
    # total on BOTH sides = running product (same pattern as MRNA); % keeps the number small
    total = total * i % 1_000_000
print(total)
