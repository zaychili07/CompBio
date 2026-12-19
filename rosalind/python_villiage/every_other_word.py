# =====================================================================
# Rosalind INI5: Working with Files (Python Village)
# =====================================================================
#
# THE PROBLEM
#   A text file has some lines. Print only the EVEN-numbered lines (2nd, 4th, 6th, ...).
#   Rosalind sample (shortened):
#       Bravely bold Sir Robin rode forth from Camelot      <- line 1 (skip)
#       Yes, brave Sir Robin turned about                   <- line 2 (print)
#       He was not afraid to die, O brave Sir Robin         <- line 3 (skip)
#       And gallantly he chickened out                      <- line 4 (print)
#
# THE BIG IDEA
#   Read every line into a list, then use a SLICE with a step of 2 to grab every
#   other line, starting from the second one.
#
# WHEN TO USE THIS AGAIN
#   Any file where useful lines alternate with other lines (e.g. a FASTA-like file
#   where every 2nd line is a sequence). Slicing with a step is the shortcut.
# =====================================================================


# ---------------------------------------------------------------------
# READ THE FILE AND PRINT EVERY OTHER LINE
# ---------------------------------------------------------------------
# exercise 5: every other word   (really every other LINE)
with open ("rosalind_ini5.txt") as f:   # "with" opens the file and closes it for you when the block ends
    lines = f.readlines()               # a list of lines; each one still ends with "\n"
    # [start:stop:step] -> start at index 1, go to the end, take every 2nd one.
    # Python counts from 0 (R counts from 1), so index 1 is the SECOND line.
    for line in lines[1::2]:
        # each line already ends with "\n", and print adds its own newline by default.
        # end = "" tells print not to add one, so we don't get blank lines in between.
        print(line, end = "")


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   with open(name) as f:   open a file safely; it closes itself when the block ends
#   f.readlines()           list of lines, each still ending in "\n"
#   lst[1::2]               slice: from index 1 to the end, every 2nd item
#   for x in lst:           loop over items directly (like Java's for-each)
#   print(x, end="")        print without adding a newline at the end
# ---------------------------------------------------------------------
