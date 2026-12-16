# Rosalind KMP: Speeding Up Motif Finding (the KMP "failure array")
# For EVERY position, ending exactly there: what's the longest piece that matches the START of the string?
#   (not counting the whole string from the beginning)
# Example: AGCAGCA -> 0 0 0 1 2 3 4
# Rosalind sample: CAGCATGGTATCACAGCAGAG -> 0 0 0 1 2 0 0 0 0 0 0 1 2 1 2 3 4 5 3 0 0
# Strings can be 100,000 letters, so checking every piece at every position is too slow.
# KMP's trick: REUSE answers you already saved instead of starting over.
# PRACTICE AGAIN: trace a small string on paper (i, length, P each step), then rewrite from memory.

# --- Step 1: read the FASTA file ---
# Only ONE f.read() - a second read gets "" because the file is already at the end
with open("rosalind_kmp.txt") as f:
    lines = f.read().strip().split("\n")   # read once, split into lines

s = "".join(lines[1:])   # line 0 is the header (>Rosalind_xxxx); glue the DNA lines together
n = len(s)


# --- Step 2: the algorithm ---
P = [0] * n     # one answer per position; position 0 is always 0
length = 0      # "the last `length` letters I read match the first `length` letters of s"
                # so s[length] = the NEXT letter of the start we hope to see

for i in range(1, n):
    # MISMATCH: don't start over - fall back to the best shorter match we already saved
    # (e.g. matched "CAGCA", next letter fails -> P[4] = 2 says "CA" still matches, try from there)
    while length > 0 and s[i] != s[length]:
        length = P[length - 1]

    # MATCH: the current letter extends the match by one
    if s[i] == s[length]:
        length = length + 1

    # save the answer for THIS position - must be INSIDE the loop (lined up with if/while)
    # (outside the loop it only saved the last position -> the output was all zeros)
    P[i] = length


# --- Step 3: write the answer to a file (too long to copy from the terminal) ---
with open("rosalind_kmp_output.txt", "w") as out:
    print(*P, file=out)    # * spreads the list out with spaces; file=out prints into the file
# Before uploading, open the file and check it isn't all zeros
