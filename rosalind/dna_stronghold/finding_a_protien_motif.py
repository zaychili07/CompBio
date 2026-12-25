# =====================================================================
# Rosalind MPRT: Finding a Protein Motif
# =====================================================================
#
# THE PROBLEM
#   The file is a list of UniProt protein IDs (up to 15), one per line.
#   For each protein, download its amino acid sequence from UniProt and find
#   every position of the N-glycosylation motif. Print the ID, then the
#   positions (counting from 1). Skip proteins with no match.
#
#   Rosalind sample (one of the IDs):
#       B5ZC00
#       -> 85 118 142 306 395
#
# THE BIOLOGY
#   N-glycosylation = the cell attaches a sugar chain to an asparagine (N).
#   It's common on proteins on the cell surface or secreted out of the cell
#   (receptors, antibodies). The enzyme only recognizes a certain pattern of
#   letters around the N, and that pattern is the motif.
#
# ---------------------------------------------------------------------
# READING THE MOTIF:  N{P}[ST]{P}
# ---------------------------------------------------------------------
#   It describes 4 letters in a row - a 4-box checklist:
#       box 1   N      exactly N
#       box 2   {P}    anything EXCEPT P        { } = "anything but"
#       box 3   [ST]   S OR T (ONE letter)      [ ] = "one of these"
#       box 4   {P}    anything EXCEPT P
#   All 4 boxes must pass. One failed box -> no match.
#
#   My mistake to remember: I first read [ST] as "S, then T" (two letters).
#   It's ONE letter that can be either S or T.
#
# MY PAPER WORK
#   MNNSTAK (length 7 -> 7 - 4 + 1 = 4 starts):
#       start 1  M N N S   M is not N          -> no
#       start 2  N N S T   all 4 pass          -> MATCH
#       start 3  N S T A   all 4 pass          -> MATCH  (overlaps start 2!)
#       start 4  S T A K   S is not N          -> no
#       answer: 2 3
#   NNSSP (the trap): start 1 NNSS matches; start 2 NSSP fails on the last P.
#       answer: 1   (record only where a match STARTS, not where it ends)
#
# MY PLAIN-ENGLISH RECIPE
#   1) Start the window at position 1.
#   2) Check the 4 letters: N, not P, S or T, not P.
#   3) If all 4 pass, write down the start position.
#   4) Move the window over by one (even after a fail - never skip ahead).
#   5) Stop after the window starts at position length - 4 + 1.
#
# ---------------------------------------------------------------------
# THE BIG IDEA: SUBS'S SLIDING WINDOW, WITH A RULE INSTEAD OF A FIXED STRING
# ---------------------------------------------------------------------
#   In SUBS the window had to EQUAL a motif string. Here each of the 4 letters
#   gets its own check. Same window, same "move by 1", same +1 for positions.
#   New: the data isn't in the file - it comes from a database on the internet.
#
# WHEN TO USE THIS AGAIN
#   Any motif written with [ ] and { } (PROSITE patterns), and any problem
#   that gives you database IDs instead of sequences.
# =====================================================================

import urllib.request   # Python's built-in web tools (like Java's import), nothing to install


# ---------------------------------------------------------------------
# STEP 1: THE MOTIF CHECKER (written and tested BEFORE the download part)
# Tested on my paper examples:
#     find_motif("MNNSTAK") -> [2, 3]
#     find_motif("NNSSP")   -> [1]
# Defined at the top so it exists before the loop uses it.
# ---------------------------------------------------------------------
def find_motif(seq):
    positions = []                       # a list to write the matches into

    # recipe step 5: starts are 0 .. len - 4 (Python counts from 0).
    # range(n) stops BEFORE n, so range(len(seq) - 3) ends at len - 4.
    # My bug: range(1, ...) started at the 2nd letter and skipped the first window.
    for i in range(len(seq) - 3):
        # recipe step 2: the window is seq[i], seq[i+1], seq[i+2], seq[i+3]
        # `and` is Java's && - it stops at the first False ("one failed box = stop")
        if (seq[i] == "N" and            # box 1: must be N
            seq[i + 1] != "P" and        # box 2: not P  (!= means "not equal", like Java)
            seq[i + 2] in "ST" and       # box 3: S or T  (`in` asks "is this letter in 'ST'?")
            seq[i + 3] != "P"):          # box 4: not P
            positions.append(i + 1)      # recipe step 3: record the START, + 1 for Rosalind's counting
    # recipe step 4 happens on its own: the for loop moves i by 1 every pass
    return positions


# ---------------------------------------------------------------------
# STEP 2: READ THE LIST OF IDs
# The file looks like:
#     B5ZC00
#     P07204_TRBM_HUMAN
#     ...
# [:-1] drops the empty string left over after the last newline.
# ---------------------------------------------------------------------
with open ("rosalind_mprt.txt") as f:
    s = f.read().split("\n")[:-1]


# ---------------------------------------------------------------------
# STEP 3: FOR EACH ID - BUILD THE URL, DOWNLOAD, GLUE, SEARCH, PRINT
# ---------------------------------------------------------------------
for pid in s:
    # UniProt only understands the part before the first underscore:
    #   "P07204_TRBM_HUMAN".split("_") -> ["P07204", "TRBM", "HUMAN"] -> [0] = "P07204"
    #   "B5ZC00".split("_")            -> ["B5ZC00"]                  -> [0] = "B5ZC00"
    # One line handles both kinds. But Rosalind wants the FULL id printed, so keep pid too.
    short = pid.split("_")[0]
    url = "https://rest.uniprot.org/uniprotkb/" + short + ".fasta"   # + glues strings, like Java

    # urlopen = open() for a website (plain open() only opens files on my disk)
    #   .read()        everything the site sent back, as raw BYTES
    #   .decode()      bytes -> normal text (without it, split crashes with a TypeError)
    #   .split("\n")   text -> list of lines
    #   [1:]           drop the first line (the FASTA header ">sp|...")
    with urllib.request.urlopen(url) as e:
        d = e.read().decode().split("\n")[1:]

    # UniProt wraps the sequence onto many lines -> glue them back into ONE string.
    # join is the opposite of split. The string in front ("") is the glue between pieces.
    seq = "".join(d)

    positions = find_motif(seq)

    # Rosalind's format: the ID on one line, the positions with spaces on the next.
    # Skip the protein completely if nothing matched.
    if len(positions) > 0:
        print(pid)
        # join only glues STRINGS, so turn the ints into strings first:
        #   [85, 118] -> ["85", "118"] -> "85 118"
        print(" ".join([str(x) for x in positions]))


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   import urllib.request          load Python's built-in web tools
#   urllib.request.urlopen(url)    open a web address (open() is only for files)
#   .read().decode()               bytes from the web -> text
#   s.split("_")[0]                the part before the first underscore
#   "".join(list)                  glue a list of strings into one (opposite of split)
#   " ".join([str(x) for x in L])  numbers -> "1 2 3" (same result as print(*L))
#   letter in "ST"                 True if the letter is S or T
#   !=                             not equal
#   a and b                        Java's a && b
#   if len(lst) > 0:               "if the list has anything in it"
# ---------------------------------------------------------------------
