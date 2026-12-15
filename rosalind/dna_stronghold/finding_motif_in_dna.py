# Rosalind SUBS: Finding a Motif in DNA
# Find every position where the short string t (the motif) appears inside s.
# Slide a window as wide as t along s, one letter at a time (matches can overlap).
# Example: s = GATATATGCATATACTT, t = ATAT -> 2 4 10

# --- Step 1: read the two strings ---
with open ("rosalind_subs.txt") as f:
    dna = f.read().split("\n")

s = dna[0]   # the long DNA string
t = dna[1]   # the motif we're looking for

# --- Step 2: slide the window and collect the matches ---
total = []   # a LIST [] to collect positions ({} would make a dictionary)

# range(START, STOP, STEP):
#   START 0, STEP 1 = check every position (step 2 would skip matches; -1 counts DOWN and runs 0 times)
#   STOP = len(s) - len(t) + 1 -> the last start where t still fits
#   e.g. 17 - 4 = 13 is the last start, and range stops BEFORE the stop, so stop = 14 (the + 1)
for i in range(0, len(s) - len(t) + 1, 1):
    # the window: len(t) letters starting at i (same sliding-window idea as PROT's s[i:i+3])
    if s[i : i + len(t)] == t:
        total.append(i + 1)   # + 1 because Python counts from 0 but Rosalind counts from 1
        # append uses ( ) because it's a function, and it goes on the LIST, not on t (a string)

# --- Step 3: print once, AFTER the loop (not indented) ---
print(*total)   # * unpacks the list -> numbers with spaces, no brackets (the PERM trick)
