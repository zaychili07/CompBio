# =====================================================================
# Rosalind SORT: Sorting by Reversals
# =====================================================================
#
# THE PROBLEM
#   The file has ONE pair of lists, each the numbers 1-10 in some order.
#   Print the fewest flips to turn the first list into the second (like REAR),
#   AND then print WHICH flips, one per line, as "start end" positions counted from 1.
#
#   Sample:
#       1 2 3 4 5 6 7 8 9 10
#       1 8 9 3 2 7 6 5 4 10
#   Answer:
#       2
#       4 9      <- flip positions 4..9:  1 2 3 [9 8 7 6 5 4] 10
#       2 5      <- flip positions 2..5:  1 [8 9 3 2] 7 6 5 4 10   = the target!
#   (Rosalind accepts ANY correct set of flips, as long as there are the fewest.)
#
#   My paper mistake: I swapped only the two END numbers. A flip (reversal) turns
#   the WHOLE stretch around, so everything in between moves too. Positions stay
#   fixed; the numbers move - so recount positions on the NEW list after each flip.
#
# ---------------------------------------------------------------------
# THE BIG IDEA: REAR + "REMEMBER HOW YOU GOT HERE"
# ---------------------------------------------------------------------
#   The search is the same two-sided breadth-first search as REAR
#   (see reversal_distance.py for how BFS and meet-in-the-middle work).
#
#   What's new: in REAR, `seen` was a SET - it only answered "have I been here?".
#   Now `seen` is a DICTIONARY, so each list also remembers HOW it was made:
#       seen[new_list] = (parent_list, i, j)    "I came from parent_list by flipping i..j"
#   It's a family tree: every list points back to its parent.
#   (Same idea as `came_from` in LGIS - store a pointer, follow it back at the end.)
#
#   When the two searches meet, follow the pointers:
#       start --flip--> ... --flip--> MEET <--flip-- ... <--flip-- target
#             (side A's pointers)            (side B's pointers)
#   Side A: walk MEET back to start, then reverse the list of flips (we walked backwards).
#   Side B: walk MEET to target - already in the right order, NO reverse.
#       Why? Flipping the same stretch twice puts it back. Side B stored
#       "flipping i..j on parent made this list", so flipping i..j on this list
#       gives you parent - that's exactly the next move toward the target.
#
# WHEN TO USE THIS AGAIN
#   Any "fewest steps" problem (BFS) where you must also show the PATH, not just
#   its length -> store a parent pointer for everything you find (a dictionary),
#   then walk the pointers back from the end. Map routes, puzzle solutions, etc.
# =====================================================================


# ---------------------------------------------------------------------
# STEP 1: READ THE FILE
# The file looks like:
#     7 10 1 8 6 3 4 2 9 5      <- start list
#     4 9 10 2 8 5 6 1 3 7      <- target list
# Only ONE pair here, so splitting on blank lines ("\n\n") gives just one chunk
# and the loop runs once. (Kept REAR's structure - it still works fine.)
# ---------------------------------------------------------------------
with open("rosalind_sort.txt") as f:
    chunks = f.read().strip().split("\n\n")   # .strip() drops the last newline; "\n\n" = split on blank lines

pairs = []
for chunk in chunks:
    lines = chunk.split("\n")                       # line 0 = start, line 1 = target
    start = [int(x) for x in lines[0].split()]      # "7 10 1 ..." -> [7, 10, 1, ...]
    target = [int(x) for x in lines[1].split()]     # int(x), NOT x(int) - the function goes on the outside

    pairs.append((start, target))                   # double ( ): append takes ONE thing - a tuple holding both


# ---------------------------------------------------------------------
# STEP 2: grow() - MAKE THE NEXT LAYER, AND REMEMBER EVERY LIST'S PARENT
# ---------------------------------------------------------------------
# layer = the lists found last round; seen = DICTIONARY of every list found so far (this side).
# Returns the new lists (the next layer). It also fills `seen` as it goes - the dictionary
# is changed in place, so the caller sees the new entries without returning it.
def grow(layer, seen):
    next_layer = []         # empty LIST ([] = list, {} = empty dict, {x} = set) - filled by .append below
    for p in layer:         # p = one list from the current layer
        for i in range(10):                 # i = where the flip STARTS: positions 0..9 (10 numbers in the list)
            for j in range(i + 1, 10):      # j = where it ENDS: always after i. Together: 9+8+...+1 = 45 flips

                # keep the front, reverse the middle chunk i..j (j+1 because slices stop BEFORE the end), keep the back
                q = p[:i] + p[i : j + 1][::-1] + p[j+1:]

                if q not in seen:           # "in" on a dictionary checks the KEYS
                    seen[q] = (p, i, j)     # dict pattern: seen[key] = value. q remembers "parent p, flip i..j"
                    next_layer.append(q)    # new list -> it belongs to the next layer

    return next_layer


# ---------------------------------------------------------------------
# STEP 3: SEARCH FROM BOTH ENDS UNTIL THEY MEET (same as REAR)
# ---------------------------------------------------------------------
answers = []    # leftover from REAR (which had 5 pairs) - not used for the printout below

for start, target, in pairs:     # the extra comma after target is harmless
    start = tuple(start)         # lists can't be dictionary keys (they can change); tuples can
    target = tuple(target)

    seen_a = {start: None}       # dictionary with one entry. None = "no parent": this is where side A begins
    layer_a = [start]            # the layer is still a plain LIST - only `seen` became a dictionary

    seen_b = {target: None}      # same for side B, starting from the target
    layer_b = [target]

    steps = 0                    # how many layers grown in total = the answer

    # .keys() = just the lists in each dictionary. Dicts can't use &, but their keys can (like sets).
    # Keep going while the two sides share NO list.
    while not (seen_a.keys() & seen_b.keys()):
        if steps % 2 == 0:                          # even step -> grow side A
            layer_a = grow(layer_a, seen_a)

        else:                                       # odd step -> grow side B (take turns)

            layer_b = grow(layer_b, seen_b)

        steps = steps + 1                           # INSIDE the loop - without it, only side A ever grows

    answers.append(steps)


# ---------------------------------------------------------------------
# STEP 4: REBUILD THE FLIPS BY FOLLOWING THE PARENT POINTERS
# (Not indented under the for loop - fine because there's only one pair, so it runs once after it.)
# ---------------------------------------------------------------------
meet = list(seen_a.keys() & seen_b.keys())[0]   # the list(s) both sides found -> take the first one

flips_a = []
flips_b = []

# Side A: walk from meet BACK to start
p = meet

while seen_a[p] != None:            # stop at start - the only list stored with None
    parent, i, j = seen_a[p]        # unpack the 3 saved things into 3 names (like "for start, target in pairs")
    flips_a.append((i + 1, j + 1))  # +1: Python counts positions from 0, Rosalind from 1
    p = parent                      # step back one list. INSIDE the loop, or p never moves -> endless loop!

flips_a.reverse()                   # we walked meet -> start, so flip the order to start -> meet (like LGIS)

# Side B: walk from meet FORWARD to target
p = meet                            # reset! after side A's loop, p is sitting at start

while seen_b[p] != None:            # stop at target - side B's list stored with None
    parent, i, j = seen_b[p]
    flips_b.append((i + 1, j + 1))
    p = parent
                                    # NO .reverse() here - these come out in the right order already


# ---------------------------------------------------------------------
# STEP 5: PRINT - the distance, then one flip per line
# ---------------------------------------------------------------------
print(steps)
for f in flips_a + flips_b:         # + on two lists joins them: start's half, then target's half
    print(*f)                       # * spreads the tuple: (4, 9) prints as "4 9"


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   {key: value}              make a dictionary with one entry ({} alone = empty dict)
#   d[key] = value            store / overwrite a value under a key
#   key in d                  is this key in the dictionary?
#   d.keys()                  just the keys - can use & like a set: a.keys() & b.keys()
#   None                      Python's "nothing here" (like null in Java, NULL in R)
#   (p, i, j)                 a tuple: group several values into one
#   parent, i, j = t          unpack a tuple into separate names
#   tuple(lst)                list -> tuple, so it can be a dictionary key
#   lst[:i] + lst[i:j+1][::-1] + lst[j+1:]   reverse just the chunk i..j
#   lst.reverse()             reverse a list in place
#   list_a + list_b           join two lists
#   print(*t)                 print items with spaces, no brackets or commas
#
# NEW PATTERN TO REMEMBER: "PARENT POINTERS"
#   while searching:  seen[new] = (old, how)        <- remember where each thing came from
#   at the end:       p = end
#                     while seen[p] != None:
#                         old, how = seen[p]
#                         path.append(how)
#                         p = old
#                     path.reverse()                <- walked backwards, so flip it
# ---------------------------------------------------------------------
