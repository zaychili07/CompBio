# Rosalind REAR: Reversal Distance
# The file has 5 pairs of lists (the numbers 1..10 in some order), separated by blank lines.
# For each pair: what's the FEWEST flips (reversals) to turn the first list into the second?
# A flip = pick a start and end position and reverse that chunk in place:
#   1 2 3 4 5  -> flip "2 3 4" ->  1 4 3 2 5
# For 10 numbers there are 45 possible flips (every start/end pair, start before end).
#
# New idea: BREADTH-FIRST SEARCH (BFS) - search layer by layer:
#   layer 0 = the start, layer 1 = everything 1 flip away, layer 2 = 2 flips away, ...
#   The first layer the target shows up in = the fewest flips.
# My paper checks with 1 2 3:  -> 3 2 1 = 1 flip,  -> 2 3 1 = 2 flips,  -> 3 1 2 = 2 flips
# Don't mix up: how many flips are POSSIBLE each step (45 = how wide a layer is)
#   vs how many flips it TAKES (the layer where the target appears = the answer).

# --- Step 1: read the pairs (three layers of splitting: file -> chunks -> lines -> numbers) ---
with open("rosalind_rear.txt") as f:
    chunks = f.read().strip().split("\n\n")   # a blank line = two newlines in a row -> one chunk per pair
                                              # no [1:] - there's no count at the top, every chunk is real
pairs = []
for chunk in chunks:
    lines = chunk.split("\n")                          # each chunk = 2 lines
    start = [int(x) for x in lines[0].split()]         # line -> numbers (the IEV line)
    target = [int(x) for x in lines[1].split()]
    pairs.append((start, target))   # DOUBLE parentheses: append takes ONE thing, (start, target) packs two into one tuple


# --- Step 2: grow one BFS layer (a FUNCTION - like a Java method; def = define, return = hand back the result) ---
def grow(layer, seen):
    next_layer = []
    for p in layer:                       # every arrangement in this layer
        for i in range(10):               # flip start
            for j in range(i + 1, 10):    # flip end - always AFTER the start, so all 45 flips once each
                # before the chunk + the chunk REVERSED ([::-1] = step backwards) + after the chunk
                q = p[:i] + p[i:j+1][::-1] + p[j+1:]
                if q not in seen:         # never visit the same arrangement twice
                    seen.add(q)
                    next_layer.append(q)
    return next_layer


# --- Step 3: search from BOTH ends and meet in the middle ---
# My first version searched from the start only. It got 4 on the first pair in ~2 seconds,
#   but each layer is ~45x bigger than the last, so a 9-flip pair would take forever.
# Searching from both ends: 9 flips = ~5 layers + ~4 layers, and the early layers are small.
# This works because flips can be undone (flip the same chunk again), so going backwards from the target is fine.
answers = []
for start, target in pairs:         # unpack each pair while looping
    start = tuple(start)            # sets only hold things that can't change -> list to tuple
    target = tuple(target)

    seen_a = {start}       # side A grows from the start   ({x} = a set with x in it; {} alone = an empty DICTIONARY)
    layer_a = [start]
    seen_b = {target}      # side B grows from the target
    layer_b = [target]
    steps = 0              # total layers grown on BOTH sides = total flips

    # seen_a & seen_b = what the two sides have IN COMMON; empty counts as False
    # so: keep going until the two searches meet (if start == target, they already have, and the answer is 0)
    while not (seen_a & seen_b):
        if steps % 2 == 0:                         # % = remainder: even steps grow A, odd steps grow B (take turns)
            layer_a = grow(layer_a, seen_a)
        else:
            layer_b = grow(layer_b, seen_b)
        steps = steps + 1

    answers.append(steps)

print(*answers)   # takes ~15 seconds for all 5 pairs
