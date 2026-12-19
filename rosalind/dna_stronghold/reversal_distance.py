# =====================================================================
# Rosalind REAR: Reversal Distance
# =====================================================================
#
# THE PROBLEM
#   The file has 5 pairs of lists. Each list is the numbers 1-10 in some order.
#   For each pair: what is the FEWEST number of flips to turn the first list into the second?
#
# WHAT A "FLIP" IS
#   Pick a chunk of the list and reverse it in place. Everything else stays put.
#       1 2 3 4 5   --flip the chunk "2 3 4"-->   1 4 3 2 5
#   A list of 10 numbers has 45 different flips you could make
#   (every possible start position paired with every end position after it).
#
# ---------------------------------------------------------------------
# THE BIG IDEA: BREADTH-FIRST SEARCH (BFS)
# ---------------------------------------------------------------------
#   Search in LAYERS, like ripples spreading out in water:
#       layer 0 = the start list
#       layer 1 = every list you can make with 1 flip
#       layer 2 = every list you can make with 2 flips
#       ...
#   Keep making layers until the target list shows up.
#   The layer number where it first shows up = the fewest flips.
#   (It's always the fewest, because you finish ALL 1-flip lists before ANY 2-flip list.)
#
#   Worked example on paper, 1 2 3 -> 2 3 1:
#       layer 0:  1 2 3
#       layer 1:  2 1 3    1 3 2    3 2 1        <- target not here
#       layer 2:  flip 2 1 3 at the end -> 2 3 1 <- found it! answer = 2
#
#   Don't mix these two numbers up:
#       45 = how many flips are POSSIBLE from each list (how WIDE each layer gets)
#       the answer = how many flips it TAKES (WHICH layer the target is in)
#
# WHEN TO USE BFS AGAIN
#   Any problem that sounds like: "what's the FEWEST steps / moves / changes
#   to get from A to B?" -> think BFS.
#   You need: a start, a target, and a way to list every possible next step.
#   Here: start = first list, target = second list, next steps = the 45 flips.
#
# THE SPEED TRICK: SEARCH FROM BOTH ENDS AND MEET IN THE MIDDLE
#   Each layer is about 45x bigger than the one before it, so deep searches explode:
#   my first version (searching from the start only) solved a 4-flip pair in 2 seconds,
#   but a 9-flip pair would have taken forever.
#   Fix: grow one search from the START and another from the TARGET, taking turns.
#   When the two searches share any list, they've met - like two people digging a tunnel
#   from both sides. A 9-flip answer becomes ~5 layers + ~4 layers, and small layers are cheap.
#   This is allowed because a flip can be undone (flip the same chunk again),
#   so working backwards from the target is just as valid as working forwards.
# =====================================================================


# ---------------------------------------------------------------------
# STEP 1: READ THE FILE
# The file looks like:
#     4 1 10 6 8 3 2 9 7 5      <- start list
#     4 3 1 9 2 10 6 8 5 7      <- target list
#                               <- blank line between pairs
#     9 7 4 10 8 1 5 6 3 2
#     ...
# Split it in three layers: whole file -> chunks (one per pair) -> lines -> numbers
# ---------------------------------------------------------------------
with open("rosalind_rear.txt") as f:
    # a blank line is two newlines in a row ("\n\n"), so splitting on it gives one chunk per pair
    # .strip() first removes the newline at the very end so we don't get an empty chunk
    # NO [1:] here - this file has no count at the top, so every chunk is a real pair
    chunks = f.read().strip().split("\n\n")

pairs = []
for chunk in chunks:
    lines = chunk.split("\n")                       # each chunk has 2 lines: start and target
    start = [int(x) for x in lines[0].split()]      # turn a line of text into a list of numbers
    target = [int(x) for x in lines[1].split()]     # (same move as IEV)

    # append can only add ONE thing, so wrap the two lists in ( ) to make ONE pair (a tuple)
    # that's why it's double parentheses: append's own ( ) + the pair's ( )
    pairs.append((start, target))


# ---------------------------------------------------------------------
# STEP 2: A FUNCTION THAT GROWS ONE LAYER
# A function is like a method in Java:
#     def  = "define a function" (like writing public static ...)
#     the names in ( ) = what you give it
#     return = what it hands back
# We need the same layer-growing code for both searches, so we write it once here
# and call it twice below instead of copying it.
#
# You give it:   the current layer, and the "seen" set for that search
# It gives back: the next layer (every NEW list that's one flip away)
# ---------------------------------------------------------------------
def grow(layer, seen):
    next_layer = []
    for p in layer:                       # take each list in the current layer...
        for i in range(10):               # ...pick where the flip STARTS (positions 0-9)
            for j in range(i + 1, 10):    # ...pick where it ENDS (always after the start -> 45 flips total)

                # build the flipped list from three slices glued together:
                #   p[:i]           = everything BEFORE the chunk (unchanged)
                #   p[i:j+1][::-1]  = the chunk from i to j, REVERSED ([::-1] means "read it backwards")
                #   p[j+1:]         = everything AFTER the chunk (unchanged)
                q = p[:i] + p[i:j+1][::-1] + p[j+1:]

                # only keep lists we've never seen before - otherwise we'd go in circles
                if q not in seen:
                    seen.add(q)            # remember it
                    next_layer.append(q)   # it belongs to the next layer
    return next_layer


# ---------------------------------------------------------------------
# STEP 3: SOLVE EACH PAIR BY SEARCHING FROM BOTH ENDS
# ---------------------------------------------------------------------
answers = []
for start, target in pairs:     # loop over the pairs, unpacking each one into start and target

    # SETS only hold things that can't change. A list CAN change, a tuple CAN'T.
    # So turn the lists into tuples before putting them in a set.
    start = tuple(start)
    target = tuple(target)

    # Search A grows out from the start
    seen_a = {start}        # a SET: a bag where "is this in here?" is instant, even with millions of items
    layer_a = [start]       # careful: {start} makes a set, but {} with nothing inside makes an empty DICTIONARY
    # Search B grows out from the target
    seen_b = {target}
    layer_b = [target]

    steps = 0               # layers grown so far, on BOTH sides added together = number of flips

    # seen_a & seen_b = the lists that BOTH searches have reached ("&" on sets = what they have in common)
    # an empty set counts as False, so this reads: "keep going while the searches haven't met yet"
    # (if start and target are already the same list, they've met right away and the answer is 0)
    while not (seen_a & seen_b):
        # take turns: % 2 is the remainder after dividing by 2
        #   steps 0, 2, 4... (even) -> grow search A
        #   steps 1, 3, 5... (odd)  -> grow search B
        if steps % 2 == 0:
            layer_a = grow(layer_a, seen_a)
        else:
            layer_b = grow(layer_b, seen_b)
        steps = steps + 1   # every layer grown = one more flip

    answers.append(steps)

print(*answers)   # all 5 answers on one line with spaces. Takes ~15 seconds.


# ---------------------------------------------------------------------
# NEW PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   split("\n\n")       split text at blank lines
#   (a, b)              a tuple: like a list that can't be changed; also bundles two things into one
#   for a, b in pairs:  unpack each pair while looping
#   {x}  /  set()       a set with x in it  /  an empty set   (NOT {} - that's an empty dictionary)
#   x in seen           instant "have I seen this?" check on a set
#   seen.add(x)         put something in a set (lists use .append, sets use .add)
#   set_a & set_b       what two sets have in common
#   [::-1]              read a list or string backwards
#   def name(...):      define a function; return hands back the result
#   x % 2               remainder; 0 means even
# ---------------------------------------------------------------------
