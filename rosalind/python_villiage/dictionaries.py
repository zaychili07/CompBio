# =====================================================================
# Rosalind INI6: Dictionaries (Python Village)
# =====================================================================
#
# THE PROBLEM
#   A file has one line of words separated by spaces. Count how many times each
#   word appears and print each word with its count. Case matters ("We" != "we").
#   Rosalind sample:
#       We tried list and we tried dicts also we tried Zen
#   ->  We 1 / tried 3 / list 1 / and 1 / we 2 / dicts 1 / also 1 / Zen 1   (one per line)
#
# THE BIG IDEA
#   Use a DICTIONARY: a lookup table of key -> value (like a Java HashMap, or a named
#   list in R). Here key = the word, value = how many times we've seen it.
#
# WHEN TO USE THIS AGAIN
#   Any "count how many of each" problem: base counts, k-mer counts, codon counts.
#   Also any lookup table, like DNA complements (A -> T) or the codon table.
# =====================================================================


# ---------------------------------------------------------------------
# STEP 1: READ THE FILE INTO A LIST OF WORDS
# ---------------------------------------------------------------------
# exercise 6 dictionaries

with open ("rosalind_ini6.txt") as f:
    words = f.read().split()   # .split() with nothing inside splits on any spaces/newlines
    count = {}                 # {} = an empty dictionary (Java: new HashMap<>())

# ---------------------------------------------------------------------
# STEP 2: COUNT EACH WORD
# ---------------------------------------------------------------------
for word in words:
    if word in count:          # "in" on a dictionary checks the KEYS (Java: containsKey)
        count[word] += 1       # seen before -> add one to its count
    else:
        count[word] = 1        # first time -> create the entry. Doing += 1 here would crash
                               # (KeyError), because the key doesn't exist yet.

# ---------------------------------------------------------------------
# STEP 3: PRINT EACH WORD AND ITS COUNT
# Looping over a dictionary gives you its keys. Since Python 3.7, dictionaries keep the
# order keys were added, so words come out in the order they first appeared.
# ---------------------------------------------------------------------
for word in count:
            print(word, count[word])   # print(a, b) puts a space between them automatically


# ---------------------------------------------------------------------
# PYTHON TOOLS IN THIS PROBLEM (quick reference)
#   text.split()        split on whitespace into a list of words
#   {}                  an empty dictionary
#   key in d            does the dictionary have this key?
#   d[key] = 1          add or overwrite an entry
#   d[key] += 1         bump an existing entry (key must already exist)
#   for k in d:         loop over the keys, in the order they were added
#   print(a, b)         prints a and b with a space between
# ---------------------------------------------------------------------
