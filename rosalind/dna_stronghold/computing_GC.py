# =====================================================================
# Rosalind GC: Computing GC Content
# =====================================================================
#
# THE PROBLEM
#   The file has several DNA strings in FASTA format (a ">name" line, then the DNA).
#   GC content = what percent of a string's letters are G or C.
#   Print the NAME of the string with the highest GC content, then its percentage.
#
#   Tiny example: "GGCA" -> 3 of 4 letters are G or C -> 75.0
#   Rosalind sample answer:
#       Rosalind_0808
#       60.919540
#
# ---------------------------------------------------------------------
# THE BIG IDEA: READ FASTA, THEN KEEP A "BEST SO FAR"
# ---------------------------------------------------------------------
#   1. Split the file at ">" so each record is its own chunk (same as GRPH).
#   2. For each record: work out its GC %. If it beats the best so far, remember it.
#      (Like finding the max in Java with a loop and an if, but remembering the name too.)
#
# WHEN TO USE THIS AGAIN
#   - ANY FASTA file -> the Step 1 pattern.
#   - "Which one has the highest / lowest ___?" -> best-so-far variables + if inside a loop.
# =====================================================================


# ---------------------------------------------------------------------
# MY FIRST ATTEMPT - DON'T DO THIS. Kept as a lesson; it's inside ''' ''' so it never runs.
# What went wrong in it:
#   - open(".") opens a folder, not the rosalind file
#   - the result of f.read().split(">") is never saved in a variable, so it's thrown away
#   - {} is an empty DICTIONARY, not a list
#   - "for range in base (gcc, l)" isn't valid loop syntax (and "range" is a built-in name)
#   - you can't divide a set by a dictionary; you need to COUNT the G's and C's first
# ---------------------------------------------------------------------
'''
given a string of FASTA DNA strings find the one with the higest GC content

  with open (".") as f:
      f.read().split(">") #separates each DNA string by its ">" symbol
  l = {} #provides the list
  gcc = {"G", "C"} #isolates the G and C

  for range in base (gcc, l):
      total = (gcc / l) * 100  #computes the percentage
      if total == l: #if its the whole list
          print (total) # total will be displayed
      else:
          print("check your code again") # or just try again
'''


# ---------------------------------------------------------------------
# STEP 1: READ THE FASTA FILE
# The file looks like:
#     >Rosalind_6404
#     CCTGCGGAAGATCGGCACTAGAATAGCCAGAACCGTTTCTCTGAGGCTTCCGGCCTTCCC
#     TCCCACTAATAATTCTGAGG
#     >Rosalind_5959
#     ...            (the DNA can be wrapped over several lines)
# ---------------------------------------------------------------------
with open ("rosalind_gc.txt") as f:
   records = f.read().split(">")[1:] # one piece per record; [1:] drops the empty "" before the first ">"

best_name = ""  # name of the best record so far (empty until we see one)
best_gc = -1    # start BELOW any real GC % (0-100), so the first record always beats it


# ---------------------------------------------------------------------
# STEP 2: GC % FOR EACH RECORD, KEEPING THE BEST
# ---------------------------------------------------------------------
for record in records:     # for item in collection (like Java's for-each: for (String r : records))
    lines  = record.strip().split("\n")     # cut this record into its lines
    name = lines[0]                         # first line is the name, e.g. Rosalind_6404
    seq = "".join(lines [1:])               # the rest is DNA wrapped over lines -> glue into one string
    # s.count("G") counts how many G's are in the string; / len(seq) makes it a fraction; * 100 -> %
    gc = (seq.count("G") + seq.count("C")) / len(seq) * 100     # GC percentage

    if gc > best_gc:       # a new best? remember BOTH the score and whose it was
        best_gc = gc
        best_name = name

print(best_name)
print(best_gc)


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   ''' ... '''          a multi-line string; used here to "switch off" old code
#   split(">")[1:]       split FASTA into records, dropping the empty first piece
#   .strip()             remove spaces/newlines from both ends
#   split("\n")          split text into lines
#   "".join(lst)         glue a list of strings into one string
#   s.count("G")         how many times "G" appears in s
#   len(s)               length of s
#   best-so-far          set a starting value, then replace it inside an if when something beats it
# ---------------------------------------------------------------------
